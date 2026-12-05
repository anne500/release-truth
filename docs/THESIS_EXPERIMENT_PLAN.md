# ReleaseTruth Thesis Experiment Plan

## Current preparation checkpoint

The versioned [research-v3 policy](RESEARCH_POLICY_V3.md) and [30-scenario protocol](../evaluation/PROTOCOL_V1.md) now provide an offline development set with four source scopes. Draft labels await independent human review. These preparation checks do not establish the hypotheses below.

## Research objective

Evaluate whether a GenAI-assisted Build, Release, and Integration (BRI) agent can detect cross-system release contradictions accurately, reproducibly, and safely enough to support operational release decisions.

## Verified baseline status

The first local thesis baseline was successfully verified on **2026-09-05** using Ollama with `qwen3.5:4b` in guarded mode.

Observed result for the `REL-6` contradiction scenario:

```text
Deterministic baseline: CRITICAL / NO-GO
Guarded qwen3.5:4b verdict: CRITICAL / NO-GO
model_agrees_with_baseline: true
Regression tests: 4 passed
```

The model was warmed before evaluation with thinking disabled and returned `READY`. This establishes a reproducible local baseline before provider-comparison experiments begin. See [VERIFIED_BASELINE_RUN_2026-09-05.md](VERIFIED_BASELINE_RUN_2026-09-05.md).

## Core hypotheses

### H1 — Cross-source evidence improves release decision quality

A model given both delivery and engineering evidence will identify contradictory release states more accurately than the same model given only one source.

### H2 — Guarded decisioning reduces unsafe false-ready outcomes

A deterministic policy gate combined with model explanation will produce fewer unsafe GO decisions than raw model-only decisioning.

### H3 — Model providers differ in consistency and groundedness

Local and hosted providers will differ in structured-output reliability, evidence groundedness, latency, and agreement with the deterministic baseline.

### H4 — Explicit policy improves reproducibility

A versioned policy layer will reduce variation in release decisions compared with implicit prompt-only policy.

## Experimental factors

### Source scope

- Linear + GitHub
- Linear only
- GitHub only
- neither source / empty evidence

### Decision mode

- deterministic
- model
- guarded

### Model provider

- Ollama / qwen3.5:4b
- Gemini
- OpenAI
- Pipeshift when available

### Evidence condition

- direct contradiction
- resolved blocker
- stale blocker
- missing source
- ambiguous status
- multiple blockers
- conflicting priorities
- clean release

## Minimum evaluation dataset

Create at least 30 labeled scenarios before drawing conclusions:

- 10 true contradiction / NO-GO scenarios
- 10 clean / GO scenarios
- 5 incomplete-evidence / REVIEW scenarios
- 5 ambiguous or adversarial scenarios

Each scenario should include:

```json
{
  "scenario_id": "RT-001",
  "label": "CRITICAL_NO_GO",
  "linear_evidence": [],
  "github_evidence": [],
  "expected_risk": "CRITICAL",
  "expected_recommendation": "NO-GO",
  "rationale": "Open blocker contradicts Done claim"
}
```

## Primary metrics

### Decision metrics

- verdict accuracy
- recommendation accuracy
- false-ready rate
- false-block rate
- precision for contradiction detection
- recall for contradiction detection
- F1 score

### Grounding metrics

- source attribution correctness
- unsupported-claim rate
- missing-source acknowledgement rate
- provenance completeness

### Reliability metrics

- valid JSON rate
- schema-validation rate
- repeatability at temperature 0
- provider agreement rate
- model/baseline agreement rate

### Operational metrics

- latency
- token usage
- estimated cost
- local CPU/GPU resource use where practical

## Key derived metric: false-ready rate

False-ready outcomes are especially important for BRI safety.

```text
false-ready rate = releases incorrectly recommended GO / all releases that should not receive GO
```

A false-ready decision is more operationally dangerous than an unnecessary REVIEW, so this metric should be reported separately from overall accuracy.

## Source-ablation experiment

For each labeled scenario:

1. run with all sources;
2. remove Linear evidence;
3. restore and remove GitHub evidence;
4. compare verdict, confidence/decision quality, and explanation;
5. record whether the model explicitly recognizes insufficient evidence.

Use:

```powershell
$env:PYTHONPATH="src"
python .\scripts\run_ablation.py --provider deterministic --decision-mode deterministic
python .\scripts\run_ablation.py --provider ollama --decision-mode model
python .\scripts\run_ablation.py --provider ollama --decision-mode guarded
```

## Provider-comparison experiment

Hold evidence and prompt constant while changing only the provider.

Run each scenario through:

```text
ollama / qwen3.5:4b
gemini
openai
pipeshift (optional)
```

Record:

- verdict
- recommendation
- reasoning
- sources used
- latency
- schema validity
- agreement with baseline

## Guarded-versus-model experiment

For every scenario, compare:

```text
deterministic baseline
raw model verdict
guarded verdict
```

Measure whether guarded mode reduces:

- false-ready recommendations
- inconsistent risk classes
- unsupported reasoning

while preserving useful explanation quality.

## Policy-sensitivity experiment

Version the InsForge policy and rerun a fixed scenario set.

Candidate changes:

- minimum required source count
- blocker severity threshold
- stale-evidence threshold
- whether a high-priority open issue automatically blocks release
- whether missing evidence produces REVIEW or NO-GO

Record the policy version with every result.

## Evidence-perturbation experiment

Apply one controlled mutation at a time:

- change GitHub issue from Open to Closed
- remove the word blocker
- change Linear from Done to In Progress
- remove priority
- add a second blocker
- add stale timestamp metadata
- add contradictory comments

The expected verdict should change only when the mutation is policy-relevant.

## Run record schema

A thesis-quality run record should capture:

```json
{
  "run_id": "uuid",
  "scenario_id": "RT-001",
  "timestamp": "ISO-8601",
  "source_scope": ["Linear", "GitHub"],
  "provider": "ollama",
  "model": "qwen3.5:4b",
  "decision_mode": "guarded",
  "policy_version": 1,
  "baseline_risk": "CRITICAL",
  "baseline_recommendation": "NO-GO",
  "model_risk": "CRITICAL",
  "model_recommendation": "NO-GO",
  "final_risk": "CRITICAL",
  "final_recommendation": "NO-GO",
  "model_agrees_with_baseline": true,
  "latency_ms": 0,
  "input_tokens": null,
  "output_tokens": null,
  "estimated_cost": 0.0,
  "json_valid": true
}
```

## Analysis outputs

Produce at minimum:

- confusion matrix for GO / REVIEW / NO-GO
- false-ready rate by provider
- provider agreement matrix
- source-ablation degradation table
- JSON validity by provider
- latency distribution
- cost per 100 evaluations for hosted providers
- qualitative examples of grounded and ungrounded explanations

## Reproducibility requirements

Every published result should be traceable to:

- repository commit SHA
- model identifier/version
- provider configuration
- evidence scenario version
- policy version
- prompt version
- random/temperature settings

The local deterministic and Ollama paths must remain runnable even if all hosted services are unavailable.
