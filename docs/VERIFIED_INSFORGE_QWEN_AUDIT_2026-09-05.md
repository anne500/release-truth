# Verified InsForge Qwen Audit Record — 2026-09-05

This record captures the thesis-era ReleaseTruth audit row stored in InsForge after the first verified local Ollama/Qwen baseline run.

## Audit identity

- InsForge table: `public.analysis_runs`
- Row id: `6`
- Release key: `REL-6`
- Experiment label: `baseline-cross-source-guarded`
- Created at: `2026-09-05T22:06:08.256Z`

## Inference configuration

- Provider: `ollama`
- Model: `qwen3.5:4b`
- Decision mode: `guarded`
- Source scope: `Linear + GitHub`

## Decision comparison

| Signal | Risk | Recommendation |
|---|---|---|
| Deterministic baseline | `CRITICAL` | `NO-GO` |
| Qwen model verdict | `CRITICAL` | `NO-GO` |

Model agreement with deterministic baseline: `true`

Final ReleaseTruth verdict:

```text
CRITICAL / NO-GO
```

Regression test status:

```text
4 passed
```

## Research significance

This InsForge row is the first persistent thesis audit record tying together:

1. source scope;
2. deterministic safety baseline;
3. model/provider identity;
4. guarded decision mode;
5. baseline/model agreement;
6. final release recommendation;
7. regression-test status.

It preserves the original hackathon-era audit history while extending the schema for reproducible thesis experiments.

## Screenshot

Save the corresponding InsForge query result as:

```text
docs/screenshots/13-insforge-qwen-thesis-baseline.png
```
