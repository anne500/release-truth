# Verified Source-Ablation Run — 2026-09-05

## Purpose

This run evaluates how ReleaseTruth changes its release-readiness decision when one evidence source is removed from the frozen `REL-6` contradiction fixture.

The fixture represents a historical test scenario used for research. It is **not** a statement of the current ReleaseTruth implementation status.

## Environment

- Provider: Ollama
- Model: `qwen3.5:4b`
- Local runtime: Windows / PowerShell
- Model thinking: disabled
- Decision modes: `deterministic`, `model`, `guarded`
- Evidence conditions: Linear + GitHub, Linear only, GitHub only

## Commands

```powershell
$env:PYTHONPATH="src"

python .\scripts\run_ablation.py `
  --provider deterministic `
  --decision-mode deterministic

python .\scripts\run_ablation.py `
  --provider ollama `
  --decision-mode model

python .\scripts\run_ablation.py `
  --provider ollama `
  --decision-mode guarded
```

## Observed results

| Evidence scope | Deterministic baseline | Raw Qwen model | Guarded final verdict | Raw model agrees with baseline |
|---|---|---|---|---|
| Linear + GitHub | CRITICAL / NO-GO | CRITICAL / NO-GO | CRITICAL / NO-GO | true |
| Linear only | MEDIUM / REVIEW | HIGH / NO-GO | MEDIUM / REVIEW | false |
| GitHub only | HIGH / NO-GO | CRITICAL / NO-GO | HIGH / NO-GO | false |

## Detailed interpretation

### Linear + GitHub

Both the deterministic policy and Qwen identified the direct contradiction between the Linear delivery claim and the GitHub blocker evidence. Qwen matched the deterministic baseline exactly:

```text
CRITICAL / NO-GO
```

This is the strongest evidence condition because the system can compare the delivery claim with implementation-state evidence directly.

### Linear only

The deterministic policy treated the missing GitHub evidence as incomplete evidence:

```text
MEDIUM / REVIEW
```

Raw Qwen was more conservative and escalated the condition to:

```text
HIGH / NO-GO
```

The guarded mode preserved the deterministic policy result:

```text
MEDIUM / REVIEW
```

This is an important policy-drift example: the model inferred that missing verification itself should block release, while the explicit ReleaseTruth policy requires REVIEW when only the Linear claim is available.

### GitHub only

The deterministic policy found that the open engineering blocker was sufficient to prevent release:

```text
HIGH / NO-GO
```

Raw Qwen escalated the risk classification to:

```text
CRITICAL / NO-GO
```

The guarded mode returned the policy baseline:

```text
HIGH / NO-GO
```

The model and policy agreed on the release recommendation but differed on risk severity.

## Research implications

### H1 — Cross-source evidence improves release decision quality

This single scenario is consistent with H1, but does not prove it. With both sources present, Qwen and the policy agreed exactly and could identify the contradiction directly. Removing either source changed the evidence semantics and the resulting risk assessment. A larger labeled dataset is required before making an accuracy claim.

### H2 — Guarded decisioning reduces unsafe or inconsistent model behavior

This run provides direct evidence that guarded mode constrains model policy drift. Qwen over-escalated both single-source conditions, while guarded mode restored the versioned deterministic policy result.

No false-ready outcome occurred in this scenario, so the run demonstrates correction of **over-escalation**, not yet reduction of false-ready decisions.

### H3 — Provider differences

Not tested in this run because only Ollama / Qwen was evaluated.

### H4 — Explicit policy improves reproducibility

The result is consistent with H4: when raw model judgments diverged from the explicit policy, guarded mode produced stable policy-aligned final decisions.

## Key finding

For the `REL-6` fixture, Qwen was fully aligned with the deterministic policy when both sources were present, but was more conservative than policy under single-source evidence. The guarded architecture retained Qwen's explanatory capability while enforcing the versioned release policy for the final operational verdict.

## Next experiments

1. Persist each ablation condition in InsForge.
2. Repeat each condition multiple times to measure repeatability.
3. Add empty-evidence and clean-release cases.
4. Expand to the minimum 30-scenario labeled dataset.
5. Compare Qwen with at least one hosted provider.
6. Measure latency, JSON-validity rate, false-ready rate, and false-block rate.
