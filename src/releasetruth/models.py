from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Risk = Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"]
Recommendation = Literal["GO", "REVIEW", "NO-GO"]


class EvidenceRecord(BaseModel):
    source_system: str
    record: str
    status: str
    priority: str
    supporting_text: str = ""
    release_id: str = ""
    item_id: str = ""


class ModelVerdict(BaseModel):
    release_risk: Risk
    recommendation: Recommendation
    contradiction: str
    sources_used: list[str] = Field(default_factory=list)
    reasoning: str


class ReleaseVerdict(ModelVerdict):
    provider: str
    model: str
    decision_mode: Literal["deterministic", "model", "guarded"]
    model_agrees_with_baseline: bool | None = None
    policy_version: str = "rules-v2"
    degraded: bool = False
    provider_error: str | None = None
    model_verdict: ModelVerdict | None = None
    explanation_status: Literal["deterministic", "unverified_model"] = "deterministic"
    baseline_risk: Risk | None = None
    baseline_recommendation: Recommendation | None = None
