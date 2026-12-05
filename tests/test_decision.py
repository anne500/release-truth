from releasetruth.decision import deterministic_release_decision
from releasetruth.models import EvidenceRecord


def linear_done() -> EvidenceRecord:
    return EvidenceRecord(
        release_id="release-truth-demo",
        item_id="REL-6",
        source_system="Linear",
        record="REL-6 ReleaseTruth production integrations",
        status="Done",
        priority="Urgent",
        supporting_text="Official delivery status: Done.",
    )


def github_blocker() -> EvidenceRecord:
    return EvidenceRecord(
        release_id="release-truth-demo",
        item_id="REL-6",
        source_system="GitHub",
        record="ReleaseTruth production integrations incomplete",
        status="Open",
        priority="Release blocker",
        supporting_text="Implementation is incomplete and blocks release.",
    )


def github_clear() -> EvidenceRecord:
    return EvidenceRecord(
        release_id="release-truth-demo",
        item_id="REL-6",
        source_system="GitHub",
        record="ReleaseTruth implementation complete",
        status="Closed",
        priority="Normal",
        supporting_text="Implementation complete and blocker resolved.",
    )


def test_cross_source_contradiction_is_critical_no_go() -> None:
    verdict = deterministic_release_decision([linear_done(), github_blocker()])
    assert verdict.release_risk == "CRITICAL"
    assert verdict.recommendation == "NO-GO"


def test_linear_only_is_review_not_go() -> None:
    verdict = deterministic_release_decision([linear_done()])
    assert verdict.release_risk == "MEDIUM"
    assert verdict.recommendation == "REVIEW"


def test_github_blocker_alone_is_no_go() -> None:
    verdict = deterministic_release_decision([github_blocker()])
    assert verdict.release_risk == "HIGH"
    assert verdict.recommendation == "NO-GO"


def test_complete_cross_source_evidence_can_go() -> None:
    verdict = deterministic_release_decision([linear_done(), github_clear()])
    assert verdict.release_risk == "LOW"
    assert verdict.recommendation == "GO"
