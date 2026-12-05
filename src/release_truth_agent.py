#!/usr/bin/env python3
"""ReleaseTruth CLI.

Primary thesis baseline: local Ollama + qwen3.5:4b.
Optional providers: Gemini, OpenAI, Pipeshift.
Decision modes:
- deterministic: rules only
- model: model verdict is authoritative (research comparison)
- guarded: deterministic verdict + separately retained model response (default)
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv

from releasetruth.agent import ReleaseTruthAgent


def load_evidence(path: str) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def hydradb_recall(query: str) -> dict[str, Any]:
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


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="ReleaseTruth release-readiness agent")
    parser.add_argument(
        "--offline",
        "--evidence",
        dest="evidence_path",
        default="evidence/linked_hydradb_results.json",
        help="Path to normalized HydraDB evidence JSON",
    )
    parser.add_argument(
        "--provider",
        choices=["ollama", "gemini", "openai", "pipeshift"],
        default=os.getenv("RELEASETRUTH_PROVIDER", "ollama"),
        help="Inference provider. Default: ollama",
    )
    parser.add_argument(
        "--decision-mode",
        choices=["deterministic", "model", "guarded"],
        default=os.getenv("RELEASETRUTH_DECISION_MODE", "guarded"),
        help="How model output affects the final verdict. Default: guarded",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="Retrieve the evidence bundle from HydraDB before evaluation",
    )
    parser.add_argument(
        "--query",
        default=(
            "Compare the Linear issue REL-6 titled ReleaseTruth production integrations "
            "with the GitHub issue ReleaseTruth production integrations incomplete."
        ),
    )
    args = parser.parse_args()

    payload = hydradb_recall(args.query) if args.live else load_evidence(args.evidence_path)

    if "results" not in payload:
        raise RuntimeError(
            "ReleaseTruth expects normalized evidence with a 'results' array. "
            "Use the captured evidence file or add a HydraDB response adapter for the live API schema."
        )

    agent = ReleaseTruthAgent(provider=args.provider, decision_mode=args.decision_mode)
    verdict = agent.evaluate(payload)
    print(json.dumps(verdict.model_dump(), indent=2))


if __name__ == "__main__":
    main()
