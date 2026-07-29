#!/usr/bin/env python3
"""ReleaseTruth demo agent.

Local mode uses captured HydraDB evidence from evidence/sample_hydradb_results.json.
Live mode is designed to use HydraDB retrieval and a Pipeshift-hosted decision model.
"""

from __future__ import annotations

import argparse
import json
import os
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

import requests
from dotenv import load_dotenv


@dataclass
class EvidenceRecord:
    source_system: str
    record: str
    status: str
    priority: str
    supporting_text: str


def normalize_records(payload: Dict[str, Any]) -> List[EvidenceRecord]:
    records = []
    for item in payload.get("results", []):
        records.append(
            EvidenceRecord(
                source_system=str(item.get("source_system", "Unknown")),
                record=str(item.get("record", "Untitled")),
                status=str(item.get("status", "Unknown")),
                priority=str(item.get("priority", "Unknown")),
                supporting_text=str(item.get("supporting_text", "")),
            )
        )
    return records


def deterministic_release_decision(records: List[EvidenceRecord]) -> Dict[str, Any]:
    linear_done = [r for r in records if r.source_system.lower() == "linear" and r.status.lower() == "done"]
    github_blockers = [
        r
        for r in records
        if r.source_system.lower() == "github"
        and ("open" in r.status.lower() or "blocker" in r.priority.lower())
        and "incomplete" in r.supporting_text.lower()
    ]

    if linear_done and github_blockers:
        return {
            "release_risk": "CRITICAL",
            "recommendation": "NO-GO",
            "contradiction": "Linear claims the release item is Done, but GitHub shows an open release blocker with incomplete implementation evidence.",
            "linear_evidence": [r.__dict__ for r in linear_done],
            "github_evidence": [r.__dict__ for r in github_blockers],
        }

    if github_blockers:
        return {
            "release_risk": "HIGH",
            "recommendation": "NO-GO",
            "contradiction": "GitHub reports an open blocker, but no matching Linear Done claim was retrieved.",
            "linear_evidence": [r.__dict__ for r in linear_done],
            "github_evidence": [r.__dict__ for r in github_blockers],
        }

    return {
        "release_risk": "LOW",
        "recommendation": "GO",
        "contradiction": "No cross-source contradiction retrieved.",
        "linear_evidence": [r.__dict__ for r in linear_done],
        "github_evidence": [r.__dict__ for r in github_blockers],
    }


def hydradb_recall(query: str) -> Dict[str, Any]:
    api_key = os.environ["HYDRADB_API_KEY"]
    tenant_id = os.getenv("HYDRADB_TENANT_ID", "default-tenant")
    collection = os.getenv("HYDRADB_COLLECTION", "release-truth-demo")
    base_url = os.getenv("HYDRADB_BASE_URL", "https://api.hydradb.com").rstrip("/")

    response = requests.post(
        f"{base_url}/recall/full_recall",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "tenant_id": tenant_id,
            "sub_tenant_id": collection,
            "query": query,
            "top_k": 20,
            "graph_context": True,
        },
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def pipeshift_decide(evidence_payload: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    endpoint = os.getenv("PIPESHIFT_ENDPOINT_URL")
    api_key = os.getenv("PIPESHIFT_API_KEY")
    if not endpoint or not api_key:
        return None

    prompt = {
        "task": "Return a release risk decision from cross-source evidence.",
        "required_output": [
            "linear_issue",
            "github_issue",
            "contradiction",
            "release_risk",
            "recommendation",
            "justification",
        ],
        "evidence": evidence_payload,
    }
    response = requests.post(
        endpoint,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={"input": prompt},
        timeout=60,
    )
    response.raise_for_status()
    return response.json()


def run_offline(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        payload = json.load(f)
    records = normalize_records(payload)
    model_decision = pipeshift_decide(payload)
    return model_decision or deterministic_release_decision(records)


def run_live() -> Dict[str, Any]:
    query = (
        "Compare the Linear issue REL-6 titled ReleaseTruth production integrations with the GitHub issue "
        "ReleaseTruth production integrations incomplete. Return the contradiction, risk, and GO/NO-GO decision."
    )
    hydra_payload = hydradb_recall(query)
    model_decision = pipeshift_decide(hydra_payload)
    if model_decision:
        return model_decision
    raise RuntimeError("Pipeshift endpoint is not configured. Set PIPESHIFT_ENDPOINT_URL and PIPESHIFT_API_KEY.")


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="ReleaseTruth release-readiness agent")
    parser.add_argument("--offline", metavar="PATH", help="Use sample HydraDB evidence JSON")
    parser.add_argument("--live", action="store_true", help="Use live HydraDB and Pipeshift endpoints")
    args = parser.parse_args()

    if args.live:
        decision = run_live()
    else:
        decision = run_offline(args.offline or "evidence/sample_hydradb_results.json")

    print(json.dumps(decision, indent=2))


if __name__ == "__main__":
    main()
