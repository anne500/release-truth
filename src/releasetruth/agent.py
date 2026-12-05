from __future__ import annotations

from typing import Any, Literal

import requests

from .models import ModelVerdict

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
                model="rules-v2",
                decision_mode="deterministic",
                model_agrees_with_baseline=None,
                baseline_risk=baseline.release_risk,
                baseline_recommendation=baseline.recommendation,
            )

        try:
            provider = get_provider(self.provider_name)
            model_verdict = ModelVerdict.model_validate(provider.evaluate(records))
        except (requests.RequestException, ValueError, KeyError, IndexError, TypeError) as exc:
            if self.decision_mode != "guarded":
                raise
            # Do not expose provider messages: URLs and response bodies may contain secrets.
            return ReleaseVerdict(
                **baseline.model_dump(), provider=self.provider_name, model="unavailable",
                decision_mode="guarded", degraded=True, provider_error=type(exc).__name__,
                baseline_risk=baseline.release_risk,
                baseline_recommendation=baseline.recommendation,
            )
        agrees = (
            model_verdict.release_risk == baseline.release_risk
            and model_verdict.recommendation == baseline.recommendation
        )

        if self.decision_mode == "model":
            final = model_verdict
        else:
            # Keep operational claims and provenance deterministic. Model text is
            # retained separately for research, not certified as grounded evidence.
            final = baseline

        return ReleaseVerdict(
            **final.model_dump(),
            provider=provider.name,
            model=provider.model,
            decision_mode=self.decision_mode,
            model_agrees_with_baseline=agrees,
            model_verdict=model_verdict,
            explanation_status="unverified_model" if self.decision_mode == "model" else "deterministic",
            baseline_risk=baseline.release_risk,
            baseline_recommendation=baseline.recommendation,
        )
