import pytest
from releasetruth.citation_boundary_v1 import assess_citations, publication_view

@pytest.mark.parametrize("ids,records,expected", [
    (["github:GH-1"], True, "pass"),
    (["source:GH-1"], True, "abstain"),
    (["github:GH-2"], True, "abstain"),
    ([], True, "abstain"),
    (["github:GH-1", "github:GH-1"], True, "abstain"),
    ([], False, "pass"),
    (["github:GH-1"], False, "abstain"),
    (["bundle:results[0]"], True, "abstain"),
    (["github:GH-1", "policy:required_sources"], True, "abstain"),
])
def test_boundary(ids, records, expected):
    bundle = {"results": [{"source_system": "GitHub", "source_record_id": "GH-1"}] if records else []}
    model = {"reasoning": "original", "cited_evidence_ids": ids}
    attempt = {"parsed_model": model, "baseline": {"recommendation": "REVIEW"}}
    result = publication_view(bundle, attempt)
    assert result["citation_status"] == expected
    assert result["display_reasoning"] == ("original" if expected == "pass" else None)
    assert result["policy_verdict"] == attempt["baseline"]
    assert result["factual_support"] == "not_reviewed"
    assert model == {"reasoning": "original", "cited_evidence_ids": ids}

def test_unavailable():
    result = assess_citations({"results": []}, None)
    assert result["citation_status"] == "unavailable"
    assert result["display_reasoning"] is None
