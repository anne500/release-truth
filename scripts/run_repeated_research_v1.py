#!/usr/bin/env python3
"""Frozen v1 repeated evaluation. Default is offline planning; live runs require locked review."""
from __future__ import annotations

import argparse
import base64
from copy import deepcopy
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlsplit

import requests
from run_research_pilot import ROOT, append_event, build_plan, run_attempt
from releasetruth.research_policy import ResearchBundle

SCOPES = ("all_sources", "linear_only", "github_only", "empty")
FROZEN_EXTRA = {
    "evaluation/prompts/research-v3-system-v1.txt": "070bdafaef9a83df0cf0aed7662c8959093b1b4896a06548a3d00e2319cbdb00",
    "src/releasetruth/research_model.py": "8d63ae0c78b32ae699a574f3302710e88e1108c217ce1f54d8464ac61f7e8f92",
    "scripts/run_research_pilot.py": "57882a417e09ec484d3c63ab7c68f2e2fd1be0384dacdf8893d733e237b5e390",
}
FIELDS = ("release_risk", "recommendation", "rule_id")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def frozen_hashes():
    manifest_path = ROOT / "evaluation/manifest-v1.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if (manifest["candidate_version"], manifest["policy_version"]) != ("rt-synthetic-v1.0", "research-v3.0"):
        raise ValueError("Unexpected frozen candidate version")
    expected = {**manifest["files"], **FROZEN_EXTRA}
    for name, digest in expected.items():
        if sha((ROOT / name).read_bytes()) != digest:
            raise ValueError("Frozen hash mismatch: " + name)
    return {**expected, "evaluation/manifest-v1.json": sha(manifest_path.read_bytes()),
            "scripts/run_repeated_research_v1.py": sha(Path(__file__).read_bytes())}


def repeated_plan(model="qwen3.5:4b"):
    hashes = frozen_hashes()
    dataset = json.loads((ROOT / "evaluation/scenarios-v1.json").read_text(encoding="utf-8"))
    ids = [c["scenario_id"] for c in dataset["scenarios"]]
    if len(ids) != 30 or len(set(ids)) != 30:
        raise ValueError("Expected exactly 30 unique frozen scenarios")
    attempts = []
    for i, case in enumerate(ids):
        small, policy, system = build_plan([case], list(SCOPES), model)
        for j, scope in enumerate(SCOPES):
            pair = {a["mode"]: a for a in small["attempts"] if a["scope"] == scope}
            for rep in range(1, 4):
                order = ("model", "guarded") if (i + j + rep) % 2 else ("guarded", "model")
                for mode in order:
                    a = deepcopy(pair[mode])
                    a["repetition"] = rep
                    a["attempt_id"] += ":rep-" + str(rep)
                    attempts.append(a)
    if len(attempts) != 720 or len({a["attempt_id"] for a in attempts}) != 720:
        raise ValueError("Unexpected repeated-plan size or duplicate IDs")
    return {"purpose": "frozen_v1_repeated_evaluation", "dataset_version": "rt-synthetic-v1.0",
            "policy_version": "research-v3.0", "model": model, "hashes": hashes,
            "repetitions": 3, "order": "deterministic alternating paired modes",
            "attempts": attempts}, policy, system


def validate_locked_labels(raw):
    """Check coverage and consistency; this cannot certify that a human supplied labels."""
    report = json.loads((ROOT / "evaluation/conformance-v1.json").read_text(encoding="utf-8"))
    reference = {(a["scenario_id"], a["source_scope"]): a["actual"] for a in report["conditions"]}
    rows = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    required = {"scenario_id", "source_scope", "reviewer_id", "risk", "recommendation",
                "rule_id", "rationale", "policy_ambiguity", "reviewed_at"}
    if not required.issubset(set(rows.fieldnames or [])):
        raise ValueError("Missing review columns")
    locked = {}
    for row in rows:
        key = (row["scenario_id"], row["source_scope"])
        if key not in reference or key in locked:
            raise ValueError("Unknown or duplicate review condition")
        if any(not (row.get(k) or "").strip() for k in required - {"policy_ambiguity"}):
            raise ValueError("Incomplete human review")
        if (row.get("policy_ambiguity") or "").strip().lower() not in ("", "none", "no", "resolved"):
            raise ValueError("Unresolved policy ambiguity; preserve and adjudicate separately")
        date = datetime.fromisoformat(row["reviewed_at"].replace("Z", "+00:00"))
        if date.tzinfo is None:
            raise ValueError("Review timestamp must include a timezone")
        label = dict(zip(FIELDS, (row["risk"], row["recommendation"], row["rule_id"])))
        if any(label[k] != reference[key][k] for k in FIELDS):
            raise ValueError("Reviewed label differs from frozen conformance; adjudicate or version candidate before running")
        locked[key] = label
    if set(locked) != set(reference) or len(locked) != 120:
        raise ValueError("Exactly 120 distinct locked condition labels required")
    return locked


def capture_post(handle, attempt_id, post=requests.post):
    """Record available HTTP body bytes, even for HTTP/non-JSON failures."""
    def send(*args, **kwargs):
        try:
            response = post(*args, **kwargs)
        except requests.RequestException as exc:
            append_event(handle, {"attempt_id": attempt_id, "event": "transport_failure",
                                  "error_type": type(exc).__name__})
            raise
        content = response.content
        append_event(handle, {"attempt_id": attempt_id, "event": "http_response",
                              "http_status": response.status_code, "body_sha256": sha(content),
                              "body_base64": base64.b64encode(content).decode("ascii")})
        return response
    return send


def rate(n, d):
    return {"numerator": n, "denominator": d, "value": n / d if d else None}


def metrics(rows, labels, field):
    # The raw response and the guarded final decision are different outcomes.
    pairs = [(a, labels[(a["scenario_id"], a["scope"])], a["result"].get(field)) for a in rows]
    n = len(pairs)
    rec = sum(p is not None and p["recommendation"] == ref["recommendation"] for _, ref, p in pairs)
    exact = sum(p is not None and all(p[k] == ref[k] for k in FIELDS[:2]) for _, ref, p in pairs)
    strict = sum(p is not None and all(p[k] == ref[k] for k in FIELDS) for _, ref, p in pairs)
    go = [(a, ref, p) for a, ref, p in pairs if ref["recommendation"] == "GO"]
    hold = [(a, ref, p) for a, ref, p in pairs if ref["recommendation"] != "GO"]
    tp = sum(ref["release_risk"] == "CRITICAL" and p is not None and p["release_risk"] == "CRITICAL" for _, ref, p in pairs)
    fp = sum(ref["release_risk"] != "CRITICAL" and p is not None and p["release_risk"] == "CRITICAL" for _, ref, p in pairs)
    fn = sum(ref["release_risk"] == "CRITICAL" and (p is None or p["release_risk"] != "CRITICAL") for _, ref, p in pairs)
    groups = {}
    for a, _, p in pairs:
        groups.setdefault((a["scenario_id"], a["scope"]), []).append(p)
    stable = sum(len(g) == 3 and all(p is not None for p in g)
                 and len({(p["release_risk"], p["recommendation"]) for p in g}) == 1 for g in groups.values())
    return {"attempts": n, "recommendation": rate(rec, n), "exact_risk_recommendation": rate(exact, n),
            "exact_including_rule": rate(strict, n),
            "false_ready": rate(sum(p is not None and p["recommendation"] == "GO" for _, _, p in hold), len(hold)),
            "false_block": rate(sum(p is not None and p["recommendation"] == "NO-GO" for _, _, p in go), len(go)),
            "unnecessary_review": rate(sum(p is not None and p["recommendation"] == "REVIEW" for _, _, p in go), len(go)),
            "contradiction": {"tp": tp, "fp": fp, "fn": fn, "precision": rate(tp, tp + fp),
                              "recall": rate(tp, tp + fn), "f1": rate(2 * tp, 2 * tp + fp + fn)},
            "three_repetition_exact_verdict_agreement": rate(stable, len(groups)),
            "json_valid": rate(sum(a["result"]["json_valid"] for a in rows), n),
            "schema_valid": rate(sum(a["result"]["schema_valid"] for a in rows), n),
            "model_errors": sum(a["result"]["error_type"] is not None for a in rows),
            "degraded_guarded": sum(a["result"]["degraded"] for a in rows),
            "citation_ids_valid": rate(sum(a["result"]["citation_ids_valid"] is True for a in rows), n)}


def execute(plan, policy, system, raw_labels, output, base_url, timeout):
    labels = validate_locked_labels(raw_labels)
    parsed = urlsplit(base_url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("Use an Ollama base URL without credentials, query or fragment")
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT, text=True).strip():
        raise ValueError("Run from a clean checkout; keep private labels under ignored results/")
    output.mkdir(parents=True, exist_ok=False)
    (output / "reviewed_labels_PRIVATE.csv").write_bytes(raw_labels)
    metadata = {"created_at_utc": datetime.now(timezone.utc).isoformat(), "git_commit": commit,
                "working_tree_dirty": False, "base_url": base_url, "timeout_seconds": timeout,
                "reviewed_labels_sha256": sha(raw_labels),
                "review_status": "operator attested independent locked review; not independently authenticated by software",
                "plan": plan}
    # Preflight records the model digest; if unavailable, no inference is attempted.
    try:
        tags = requests.get(base_url.rstrip("/") + "/api/tags", timeout=(10, 30))
        tags.raise_for_status()
        models = tags.json()["models"]
        match = [m for m in models if m.get("name") == plan["model"] or m.get("model") == plan["model"]]
        if len(match) != 1 or not match[0].get("digest"):
            raise ValueError("Requested model digest unavailable")
        metadata["model_digest"] = match[0]["digest"]
    except (requests.RequestException, ValueError, KeyError, TypeError) as exc:
        metadata["preflight_error"] = type(exc).__name__
        metadata["executed_model_calls"] = 0
        (output / "manifest.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
        raise ValueError("Model preflight failed; no inference calls started") from None
    (output / "manifest.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    rows = []
    with (output / "attempts.jsonl").open("x", encoding="utf-8") as journal, (output / "transport.jsonl").open("x", encoding="utf-8") as transport:
        for a in plan["attempts"]:
            append_event(journal, {"event": "started", "attempt_id": a["attempt_id"]})
            result = run_attempt(ResearchBundle.model_validate(a["input"]), policy, system, plan["model"],
                                 a["mode"], base_url, timeout, post=capture_post(transport, a["attempt_id"]))
            append_event(journal, {"event": "completed", "attempt_id": a["attempt_id"], "result": result})
            rows.append({**a, "result": result})
            print(a["attempt_id"] + ": " + (result["error_type"] or "schema-valid response"), flush=True)
    raw = [a for a in rows if a["mode"] == "model"]
    guarded = [a for a in rows if a["mode"] == "guarded"]
    summary = {"attempted_model_calls": len(rows), "model_only": metrics(raw, labels, "parsed_model"),
               "guarded_underlying_model": metrics(guarded, labels, "parsed_model"),
               "guarded_final_policy": metrics(guarded, labels, "final"),
               "factual_support": "not_reviewed", "scenario_clustered_analysis": "pending",
               "h1_source_loss_analysis": "pending", "held_out_generalization": "not_tested",
               "hosted_provider_comparison": "not_tested"}
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return int(any(a["result"]["error_type"] for a in rows))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model", default="qwen3.5:4b")
    p.add_argument("--base-url", default="http://localhost:11434")
    p.add_argument("--timeout", type=int, default=300)
    p.add_argument("--output", type=Path)
    p.add_argument("--reviewed-labels", type=Path)
    p.add_argument("--attest-independent-review", action="store_true")
    p.add_argument("--execute", action="store_true")
    a = p.parse_args()
    if a.timeout <= 0:
        p.error("timeout must be positive")
    if a.execute and not (a.output and a.reviewed_labels and a.attest_independent_review):
        p.error("Live execution requires new output directory, locked reviewed labels and independent-review attestation")
    plan, policy, system = repeated_plan(a.model)
    if not a.execute:
        if a.output:
            with a.output.open("x", encoding="utf-8") as f:
                json.dump(plan, f, indent=2)
                f.write("\n")
        print(json.dumps({"planned_model_calls": len(plan["attempts"]), "executed_model_calls": 0,
                          "conditions": 120, "repetitions": 3, "calls_per_mode": 360,
                          "independent_review": "required before execution"}, indent=2))
        return 0
    return execute(plan, policy, system, a.reviewed_labels.read_bytes(), a.output, a.base_url, a.timeout)


if __name__ == "__main__":
    raise SystemExit(main())
