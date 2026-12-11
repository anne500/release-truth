import csv
import io
import json
from pathlib import Path
import sys
from unittest.mock import Mock

import pytest
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_repeated_research_v1 as batch


def test_plan_is_frozen_and_complete():
    plan, _, _ = batch.repeated_plan()
    attempts = plan["attempts"]
    assert len(attempts) == len({a["attempt_id"] for a in attempts}) == 720
    assert sum(a["mode"] == "model" for a in attempts) == 360
    assert sum(a["mode"] == "guarded" for a in attempts) == 360
    groups = {}
    for a in attempts:
        user = json.loads(a["request"]["messages"][1]["content"])
        assert set(user) == {"policy", "bundle"}
        assert user["policy"]["max_age_seconds"] == 86400
        groups.setdefault((a["scenario_id"], a["scope"], a["repetition"]), []).append(a)
    assert len(groups) == 360
    assert all(len(g) == 2 and g[0]["request"] == g[1]["request"] and g[0]["mode"] != g[1]["mode"] for g in groups.values())


def fixture_labels():
    # Synthetic test fixture only. Not independent ratings and never saved as review evidence.
    report = json.loads((ROOT / "evaluation/conformance-v1.json").read_text())
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["scenario_id", "source_scope", "reviewer_id", "risk", "recommendation",
                "rule_id", "rationale", "policy_ambiguity", "reviewed_at"])
    for a in report["conditions"]:
        p = a["actual"]
        w.writerow([a["scenario_id"], a["source_scope"], "fixture", p["release_risk"],
                    p["recommendation"], p["rule_id"], "test only", "", "2026-12-11T12:00:00Z"])
    return out.getvalue().encode()


def test_blank_review_refused():
    with pytest.raises(ValueError):
        batch.validate_locked_labels((ROOT / "evaluation/review-ratings-v1.csv").read_bytes())


def test_review_coverage_and_mismatch():
    raw = fixture_labels()
    assert len(batch.validate_locked_labels(raw)) == 120
    with pytest.raises(ValueError):
        batch.validate_locked_labels(raw.replace(b"CRITICAL,NO-GO", b"LOW,GO", 1))
    with pytest.raises(ValueError):
        batch.validate_locked_labels(b"\n".join(raw.splitlines()[:-1]))


def test_transport_preserves_http_failure_body():
    response = requests.Response()
    response.status_code = 503
    response._content = b"not JSON"
    log = io.StringIO()
    # append_event also fsyncs in production; use an actual file in the next test.
    from tempfile import TemporaryFile
    with TemporaryFile(mode="w+", encoding="utf-8") as f:
        assert batch.capture_post(f, "x", Mock(return_value=response))() is response
        f.seek(0)
        event = json.loads(f.readline())
        assert event["http_status"] == 503
        assert batch.base64.b64decode(event["body_base64"]) == b"not JSON"


def test_transport_error_kept():
    from tempfile import TemporaryFile
    with TemporaryFile(mode="w+", encoding="utf-8") as f:
        with pytest.raises(requests.Timeout):
            batch.capture_post(f, "x", Mock(side_effect=requests.Timeout("private endpoint")))()
        f.seek(0)
        assert json.loads(f.readline()) == {"attempt_id": "x", "event": "transport_failure", "error_type": "Timeout"}


def test_model_failure_is_not_guarded_model_success():
    label = dict(release_risk="CRITICAL", recommendation="NO-GO", rule_id="R05_CONTRADICTION")
    row = {"scenario_id": "RT-001", "scope": "all_sources",
           "result": {"parsed_model": None, "final": label, "json_valid": False,
                      "schema_valid": False, "error_type": "Timeout", "degraded": True,
                      "citation_ids_valid": None}}
    labels = {("RT-001", "all_sources"): label}
    assert batch.metrics([row], labels, "parsed_model")["recommendation"]["numerator"] == 0
    g = batch.metrics([row], labels, "final")
    assert g["recommendation"]["numerator"] == 1 and g["model_errors"] == 1
    assert g["false_block"]["value"] is None
