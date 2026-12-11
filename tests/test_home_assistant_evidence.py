"""Actual exported evidence, plus deliberate mutations (not new live runs)."""
import copy
import json
from pathlib import Path

import pytest

from releasetruth.home_assistant_evidence import build_bundle, validate_candidate
from releasetruth.research_policy import ResearchPolicy, evaluate_research_bundle

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = json.loads((ROOT / "docs/verification/evidence/home-assistant-actions-20261211/snapshot.json").read_text(encoding="utf-8"))
POLICY = ResearchPolicy.model_validate_json((ROOT / "policies/research-v3.json").read_text())
CLOCK = "2026-12-11T18:07:17Z"


@pytest.mark.parametrize("index", [0, 1])
def test_actual_snapshot_requires_delivery_review(index):
    candidate = DOCUMENT["snapshots"][index]
    bundle = build_bundle(DOCUMENT, candidate, as_of=CLOCK)
    assert bundle.results[0].status == "success"
    assert len(bundle.results) == 1 and bundle.results[0].source_system == "github"
    verdict = evaluate_research_bundle(bundle, POLICY)
    assert (verdict.recommendation, verdict.rule_id) == ("REVIEW", "R08_COVERAGE")


@pytest.mark.parametrize("field", ["commit", "attempt", "clock", "test_count", "artifact", "release"])
def test_inconsistent_evidence_rejected(field):
    candidate = copy.deepcopy(DOCUMENT["snapshots"][0])
    if field == "commit":
        candidate["jobs"][0]["head_sha"] = "0" * 40
    elif field == "attempt":
        candidate["jobs"][0]["run_attempt"] = 2
    elif field == "clock":
        candidate["jobs"][0]["completed_at"] = "2026-12-10T00:00:00Z"
    elif field == "test_count":
        candidate["test_evidence"]["passed"] = 99
    elif field == "artifact":
        candidate["artifacts"][0]["workflow_run"]["id"] = 0
    else:
        candidate["release_candidate_id"] = "unrelated-release"
    with pytest.raises(ValueError):
        validate_candidate(candidate)


def test_stale_actual_snapshot_requires_review():
    candidate = DOCUMENT["snapshots"][0]
    bundle = build_bundle(DOCUMENT, candidate, as_of="2026-12-12T18:07:18Z")
    verdict = evaluate_research_bundle(bundle, POLICY)
    assert (verdict.recommendation, verdict.rule_id) == ("REVIEW", "R07_FRESHNESS")
