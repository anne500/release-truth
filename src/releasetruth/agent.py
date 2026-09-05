from __future__ import annotations

from typing import Any, Literal

from .decision import deterministic_release_decision
from .models import EvidenceRecord, ReleaseVerdict
from .providers import get_provider

DecisionMode = Literal["deterministic", "model", "guarded"]


def normalize_records(payload: dict[str, Any]) -> list[EvidenceRecord]:
    return [EvidenceRecord.model_validate(item) for item in payload.get("results", [])]


class ReleaseTruthAgent:
    def __init__(self, provider: str = "ollama", decision_mode: DecisionMode = "guarded") -> None:
        self.provider_name = provider
        self.decision_mode = decision_mode

    def evaluate(self, payload: dict[str, Any]) -> ReleaseVerdict:
        records = normalize_records(payload)
        baseline = deterministic_release_decision(records)

        if self.decision_mode == "deterministic":
            return ReleaseVerdict(
                **baseline.model_dump(),
                provider="deterministic",
                model="rules-v1",
                decision_mode="deterministic",
                model_agrees_with_baseline=None,
                baseline_risk=baseline.release_risk,
                baseline_recommendation=baseline.recommendation,
            )

        provider = get_provider(self.provider_name)
        model_verdict = provider.evaluate(records)
        agrees = (
            model_verdict.release_risk == baseline.release_risk
            and model_verdict.recommendation == baseline.recommendation
        )

        if self.decision_mode == "model":
            final = model_verdict
        else:
            # Guarded mode keeps the deterministic safety decision authoritative while
            # using the model for evidence-grounded explanation and research comparison.
            final = baseline.model_copy(
                update={
                    "contradiction": model_verdict.contradiction,
                    "sources_used": model_verdict.sources_used,
                    "reasoning": model_verdict.reasoning,
                }
            )

        return ReleaseVerdict(
            **final.model_dump(),
            provider=provider.name,
            model=provider.model,
            decision_mode=self.decision_mode,
            model_agrees_with_baseline=agrees,
            baseline_risk=baseline.release_risk,
            baseline_recommendation=baseline.recommendation,
        )
