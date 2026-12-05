"""Opt-in offline research policy. Does not change the rules-v2 CLI/provider path."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ResearchPolicy(StrictModel):
    policy_version: str
    max_age_seconds: int = Field(gt=0)
    future_tolerance_seconds: int = Field(ge=0)
    required_sources: list[str]
    blocker_priorities: list[str]
    github_open_statuses: list[str]
    github_closed_statuses: list[str]
    linear_complete_statuses: list[str]

    @model_validator(mode="after")
    def validate_supported_policy(self):
        if set(self.required_sources) != {"linear", "github"} or len(self.required_sources) != 2:
            raise ValueError("This research policy requires exactly linear and github")
        if not self.policy_version.strip():
            raise ValueError("policy_version is required")
        for field in ("blocker_priorities", "github_open_statuses", "github_closed_statuses", "linear_complete_statuses"):
            values = getattr(self, field)
            if not values or len(values) != len(set(values)) or any(not v or v != v.strip().lower() for v in values):
                raise ValueError(f"{field} must contain unique nonempty normalized values")
        if set(self.github_open_statuses) & set(self.github_closed_statuses):
            raise ValueError("Open and closed status sets must be disjoint")
        return self


class Snapshot(StrictModel):
    source_system: str
    source_record_id: str
    release_id: str
    item_id: str
    status: str
    priority: str
    observed_at: str | None = None
    supporting_text: str = ""


class ResearchBundle(StrictModel):
    release_id: str
    expected_item_ids: list[str]
    as_of: str
    results: list[Snapshot]


class ResearchDecision(StrictModel):
    policy_version: str
    release_risk: Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"]
    recommendation: Literal["GO", "REVIEW", "NO-GO"]
    rule_id: str
    reason: str
    evidence_ids: list[str]
    excluded_evidence_ids: list[str]


def normalized(value: str) -> str:
    return value.strip().lower()


def utc_time(value: str | None) -> datetime:
    if not value:
        raise ValueError("timestamp missing")
    value_dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if value_dt.tzinfo is None or value_dt.utcoffset() is None:
        raise ValueError("timezone required")
    return value_dt.astimezone(timezone.utc)


def evaluate_research_bundle(bundle: ResearchBundle, policy: ResearchPolicy) -> ResearchDecision:
    """Evaluate structured fields at a fixed clock; supporting_text is untrusted data.

    Precedence: invalid identity/conflicting snapshots -> REVIEW; reliable fresh
    blocker -> NO-GO; evidence gaps -> REVIEW; complete resolved evidence -> GO.
    No latest-record guessing, prose interpretation, or hidden wall-clock use.
    """
    excluded: list[str] = []

    def key(r: Snapshot) -> str:
        return f"{normalized(r.source_system)}:{r.source_record_id.strip()}"

    def decision(risk, recommendation, rule, reason, used=()):
        return ResearchDecision(
            policy_version=policy.policy_version, release_risk=risk,
            recommendation=recommendation, rule_id=rule, reason=reason,
            evidence_ids=sorted({key(r) for r in used}),
            excluded_evidence_ids=sorted(set(excluded)),
        )

    def review(rule, reason):
        return decision("MEDIUM", "REVIEW", rule, reason)

    ids = [v.strip() for v in bundle.expected_item_ids]
    if not bundle.release_id.strip() or not ids or any(not v for v in ids) or len(ids) != len(set(ids)):
        return review("R01_SCOPE", "A nonempty release and unique declared item inventory are required.")
    try:
        as_of = utc_time(bundle.as_of)
    except (ValueError, TypeError):
        return review("R02_CLOCK", "Evaluation time must be a valid timezone-aware timestamp.")

    # Reject mixed releases, unknown items and records without provenance before
    # treating any claim as authoritative. IDs are case-sensitive, not inferred.
    for r in bundle.results:
        if (normalized(r.source_system) not in policy.required_sources
                or not r.source_record_id.strip()
                or r.release_id.strip() != bundle.release_id.strip()
                or r.item_id.strip() not in ids):
            return review("R03_IDENTITY", "A record has unsupported source, missing provenance or invalid release/item scope.")

    fresh: list[Snapshot] = []
    for r in bundle.results:
        try:
            age = (as_of - utc_time(r.observed_at)).total_seconds()
            usable = -policy.future_tolerance_seconds <= age <= policy.max_age_seconds
        except (ValueError, TypeError):
            usable = False
        if usable:
            fresh.append(r)
        else:
            excluded.append(key(r))

    # A source record may have only one normalized structured snapshot in this
    # bundle. Even differing timestamps require explicit upstream reconciliation.
    seen: dict[str, tuple] = {}
    unique: list[Snapshot] = []
    for r in bundle.results:
        signature = (r.release_id.strip(), r.item_id.strip(), normalized(r.status),
                     normalized(r.priority), r.observed_at)
        if key(r) in seen and seen[key(r)] != signature:
            return review("R04_CONFLICT", "Conflicting snapshots of one source record require reconciliation.")
        if key(r) not in seen:
            seen[key(r)] = signature
            if r in fresh:
                unique.append(r)
    linear = [r for r in unique if normalized(r.source_system) == "linear"]
    github = [r for r in unique if normalized(r.source_system) == "github"]
    # Multiple delivery records for an item must agree on structured completion.
    for item in ids:
        states = {normalized(r.status) for r in linear if r.item_id.strip() == item}
        if len(states) > 1:
            return review("R04_CONFLICT", "Delivery records disagree about an item's status.")

    done = {r.item_id.strip() for r in linear if normalized(r.status) in policy.linear_complete_statuses}
    blockers = [r for r in github if normalized(r.status) in policy.github_open_statuses
                and normalized(r.priority) in policy.blocker_priorities]
    contradictions = [r for r in blockers if r.item_id.strip() in done]
    if contradictions:
        items = {r.item_id.strip() for r in contradictions}
        claims = [r for r in linear if r.item_id.strip() in items]
        return decision("CRITICAL", "NO-GO", "R05_CONTRADICTION",
                        "Fresh matching Done claims conflict with fresh open blockers.", claims + contradictions)
    if blockers:
        return decision("HIGH", "NO-GO", "R06_BLOCKER",
                        "Fresh declared-release blockers remain without a matching fresh Done claim.", blockers)
    if excluded:
        return review("R07_FRESHNESS", "Stale, missing, invalid or future timestamps prevent a GO decision.")
    if any(not any(r.item_id.strip() == item and normalized(r.source_system) == source for r in unique)
           for item in ids for source in policy.required_sources):
        return review("R08_COVERAGE", "Both required sources must cover every declared release item.")
    if any(normalized(r.status) not in policy.linear_complete_statuses for r in linear):
        return review("R09_DELIVERY", "Delivery status is incomplete or ambiguous.")
    if any(normalized(r.status) not in policy.github_closed_statuses for r in github):
        return review("R10_ENGINEERING", "Unresolved or ambiguous engineering status requires review.")
    return decision("LOW", "GO", "R11_READY",
                    "Declared inventory has fresh completed delivery and resolved engineering evidence.", unique)
