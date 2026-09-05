from __future__ import annotations

from .models import EvidenceRecord, ModelVerdict

REQUIRED_SOURCES = {"linear", "github"}


def deterministic_release_decision(records: list[EvidenceRecord]) -> ModelVerdict:
    sources = {r.source_system.lower() for r in records}
    linear_done = [
        r for r in records
        if r.source_system.lower() == "linear" and r.status.lower() == "done"
    ]
    github_blockers = [
        r for r in records
        if r.source_system.lower() == "github"
        and (
            "open" in r.status.lower()
            or "blocker" in r.priority.lower()
            or "incomplete" in r.supporting_text.lower()
        )
    ]

    if linear_done and github_blockers:
        return ModelVerdict(
            release_risk="CRITICAL",
            recommendation="NO-GO",
            contradiction=(
                "Linear reports the release item as Done while GitHub shows an open "
                "release blocker or incomplete implementation evidence."
            ),
            sources_used=sorted({r.source_system for r in linear_done + github_blockers}),
            reasoning=(
                "The delivery claim and engineering evidence directly conflict. "
                "An open implementation blocker overrides the Done claim."
            ),
        )

    if github_blockers:
        return ModelVerdict(
            release_risk="HIGH",
            recommendation="NO-GO",
            contradiction=(
                "GitHub reports an open implementation blocker, but no matching Linear "
                "Done claim was retrieved."
            ),
            sources_used=sorted({r.source_system for r in github_blockers}),
            reasoning="A current engineering blocker is sufficient to prevent release.",
        )

    if not REQUIRED_SOURCES.issubset(sources):
        return ModelVerdict(
            release_risk="MEDIUM",
            recommendation="REVIEW",
            contradiction="Required cross-source evidence is incomplete.",
            sources_used=sorted({r.source_system for r in records}),
            reasoning=(
                "ReleaseTruth requires both Linear and GitHub evidence. A single-source "
                "view is not sufficient for a GO decision."
            ),
        )

    return ModelVerdict(
        release_risk="LOW",
        recommendation="GO",
        contradiction="No cross-source contradiction was found in the supplied evidence.",
        sources_used=sorted({r.source_system for r in records}),
        reasoning="Both required sources were present and no blocker contradicted the delivery claim.",
    )
