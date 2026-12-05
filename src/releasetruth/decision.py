from __future__ import annotations

from .models import EvidenceRecord, ModelVerdict

REQUIRED_SOURCES = {"linear", "github"}
CLOSED = {"closed", "resolved", "done"}
OPEN = {"open", "reopened", "in progress", "todo", "to do"}


def deterministic_release_decision(records: list[EvidenceRecord]) -> ModelVerdict:
    """Evaluate one explicitly linked release bundle, never infer links from prose.

    rules-v2 uses exact normalized status/priority values. Freshness and runtime
    policy loading remain separate completion tasks.
    """
    def result(risk, recommendation, reason, used=None):
        return ModelVerdict(
            release_risk=risk, recommendation=recommendation,
            contradiction=reason, reasoning=reason,
            sources_used=sorted({r.source_system for r in (records if used is None else used)}),
        )

    if not records or any(not r.release_id.strip() or not r.item_id.strip() for r in records):
        return result("MEDIUM", "REVIEW", "Evidence requires explicit release_id and item_id links.")
    if len({r.release_id.strip() for r in records}) != 1:
        return result("MEDIUM", "REVIEW", "Mixed-release evidence requires a single release scope.")
    linear = [r for r in records if r.source_system.strip().lower() == "linear"]
    github = [r for r in records if r.source_system.strip().lower() == "github"]
    done = {r.item_id.strip() for r in linear if r.status.strip().lower() == "done"}
    blockers = [r for r in github if r.status.strip().lower() in OPEN
                and r.priority.strip().lower() in {"blocker", "release blocker"}]
    contradictions = [r for r in blockers if r.item_id.strip() in done]
    if contradictions:
        matched = [r for r in linear if r.item_id.strip() in {b.item_id.strip() for b in contradictions}
                   and r.status.strip().lower() == "done"]
        return result("CRITICAL", "NO-GO", "A matching Done claim conflicts with an open release blocker.", matched + contradictions)
    if blockers:
        return result("HIGH", "NO-GO", "An open release blocker exists without a matching Done claim.", blockers)
    sources = {r.source_system.strip().lower() for r in records}
    if not REQUIRED_SOURCES.issubset(sources):
        return result("MEDIUM", "REVIEW", "Required cross-source evidence is incomplete.")
    if sources - REQUIRED_SOURCES:
        return result("MEDIUM", "REVIEW", "Unsupported evidence source requires review.")
    if any(r.status.strip().lower() != "done" for r in linear):
        return result("MEDIUM", "REVIEW", "Delivery evidence is incomplete or ambiguous.")
    if {r.item_id.strip() for r in linear} != {r.item_id.strip() for r in github}:
        return result("MEDIUM", "REVIEW", "Evidence does not cover the same items in both sources.")
    if any(r.status.strip().lower() not in CLOSED for r in github):
        return result("MEDIUM", "REVIEW", "Open or ambiguous engineering evidence requires review.")
    return result("LOW", "GO", "All supplied items have matching Done and resolved engineering evidence.")
