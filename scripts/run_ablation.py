#!/usr/bin/env python3
"""Run the ReleaseTruth source-ablation experiment.

This reproduces the HydraDB kill-shot logic with normalized evidence:
- all sources
- Linear only
- GitHub only

Use --provider deterministic for a no-LLM baseline or --provider ollama for the
local qwen3.5:4b thesis baseline.
"""

from __future__ import annotations

import argparse
import json
from copy import deepcopy
from pathlib import Path

from releasetruth.agent import ReleaseTruthAgent


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence", default="evidence/sample_hydradb_results.json")
    parser.add_argument("--provider", default="ollama")
    parser.add_argument("--decision-mode", default="guarded", choices=["deterministic", "model", "guarded"])
    args = parser.parse_args()

    payload = json.loads(Path(args.evidence).read_text(encoding="utf-8"))
    scopes = {
        "all_sources": None,
        "linear_only": "linear",
        "github_only": "github",
    }

    output = {}
    for scope, source_filter in scopes.items():
        scoped = deepcopy(payload)
        if source_filter:
            scoped["results"] = [
                r for r in payload.get("results", [])
                if str(r.get("source_system", "")).lower() == source_filter
            ]

        agent = ReleaseTruthAgent(provider=args.provider, decision_mode=args.decision_mode)
        output[scope] = agent.evaluate(scoped).model_dump()

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
