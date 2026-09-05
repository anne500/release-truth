# Verified Local Baseline Run — 2026-09-05

This record captures the first verified local thesis baseline run of ReleaseTruth using Ollama with `qwen3.5:4b` in guarded mode.

## Environment

- Platform: Windows PowerShell
- Inference runtime: Ollama
- Model: `qwen3.5:4b`
- Decision mode: `guarded`
- Thinking: disabled
- Evidence fixture: `evidence/sample_hydradb_results.json`
- Deterministic safety baseline: enabled

## Warm-up

The demo script warmed the local model before evaluation and received:

```text
Ollama warm-up response: READY
```

## Deterministic baseline

The deterministic safety policy returned:

```json
{
  "release_risk": "CRITICAL",
  "recommendation": "NO-GO",
  "provider": "deterministic",
  "decision_mode": "deterministic",
  "baseline_risk": "CRITICAL",
  "baseline_recommendation": "NO-GO"
}
```

The baseline identified a direct contradiction between the Linear delivery claim and the open GitHub release blocker.

## Guarded Ollama/Qwen verdict

The local Qwen evaluation returned a schema-valid verdict with:

```json
{
  "release_risk": "CRITICAL",
  "recommendation": "NO-GO",
  "provider": "ollama",
  "model": "qwen3.5:4b",
  "decision_mode": "guarded",
  "model_agrees_with_baseline": true,
  "baseline_risk": "CRITICAL",
  "baseline_recommendation": "NO-GO"
}
```

The model explanation explicitly recognized that Linear marked the release as Done while GitHub showed an open production release blocker, and it agreed with the deterministic safety baseline.

## Test result

```text
4 passed
```

The deterministic regression suite verified:

- cross-source contradiction → `CRITICAL / NO-GO`
- Linear-only evidence → `MEDIUM / REVIEW`
- GitHub blocker only → `HIGH / NO-GO`
- both required sources with no blocker → `LOW / GO`

## Persistent InsForge audit record

The verified run was persisted in `public.analysis_runs` with:

```text
id: 6
release_key: REL-6
experiment_label: baseline-cross-source-guarded
provider: ollama
model_name: qwen3.5:4b
decision_mode: guarded
source_scope: Linear + GitHub
baseline_risk: CRITICAL
baseline_recommendation: NO-GO
model_risk: CRITICAL
model_recommendation: NO-GO
model_agrees_with_baseline: true
release_risk: CRITICAL
recommendation: NO-GO
test_status: 4 passed
```

See [Verified InsForge Qwen Audit Record](VERIFIED_INSFORGE_QWEN_AUDIT_2026-09-05.md).

## Research significance

This run establishes a reproducible local baseline that does not depend on Pipeshift, RocketRide, or any hosted LLM API. It demonstrates the thesis design goal of separating:

1. evidence acquisition;
2. deterministic release-safety policy;
3. model-based explanation and comparison;
4. auditable run recording.

The guarded architecture preserved the safety decision while still allowing the local LLM to provide a grounded explanation.

## Evidence screenshots

The successful PowerShell run is stored as:

```text
docs/screenshots/12-ollama-qwen-guarded-baseline.png
```

The corresponding InsForge thesis audit should be stored as:

```text
docs/screenshots/13-insforge-qwen-thesis-baseline.png
```
