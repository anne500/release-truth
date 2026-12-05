# ReleaseTruth

> **Truth before release.**

ReleaseTruth is an evidence-grounded AI agent for Build, Release, and Integration (BRI) engineering. It detects when delivery tracking says a release is complete while current engineering evidence still shows open blockers, then produces an auditable **GO**, **REVIEW**, or **NO-GO** recommendation.

The central question is deliberately cross-system:

> **Which release items marked Done in Linear are contradicted by open GitHub issues showing incomplete implementation?**

The demonstrated `REL-6` scenario joins a Linear `Done` claim with an open GitHub release blocker and produces:

```text
Release risk: CRITICAL
Recommendation: NO-GO
```

## 🎯 Completion status

See the [completion tracker](docs/COMPLETION_TRACKER.md) and [rules-v2 safety checkpoint](docs/verification/CORE_SAFETY_20261205.md). The current core uses explicit release/item links and returns a degraded deterministic verdict when guarded inference fails. Model responses remain separately available for research.

The September results below describe rules-v1. Current defaults use a separately annotated linked fixture; original evidence and results are preserved.

## Thesis direction

ReleaseTruth began as an Agents You Love 2 hackathon prototype and is now being developed as a reproducible research artifact for a PhD study of GenAI-assisted BRI engineering.

The inference layer is now **provider-independent**. Pipeshift is retained as an optional historical adapter rather than a hard dependency.

The primary thesis baseline is:

```text
Ollama + qwen3.5:4b
```

Optional comparison providers include Gemini, OpenAI, and Pipeshift.

Read the [thesis inference architecture](docs/THESIS_INFERENCE_ARCHITECTURE.md).

## Architecture

![ReleaseTruth thesis architecture](docs/release-truth-thesis-architecture.svg)

```text
Linear ─┐
        ├──> HydraDB evidence bundle ───> ReleaseTruth Agent
GitHub ─┘                                      │
                                               ├── deterministic safety baseline
                                               │
                                               └── inference provider adapter
                                                     ├── Ollama + qwen3.5:4b
                                                     ├── Gemini
                                                     ├── OpenAI
                                                     └── Pipeshift (optional)
                                                          │
                                                          v
                                              structured release verdict
                                                          │
                                                          v
                                              InsForge policy + audit history
```

RocketRide remains available as an optional orchestration experiment, but ReleaseTruth correctness no longer depends on it.

## Decision modes

ReleaseTruth supports three research/operational modes:

| Mode | Behavior |
|---|---|
| `deterministic` | Rules-only baseline; no LLM required |
| `model` | Model verdict is authoritative; useful for raw LLM evaluation |
| `guarded` | Deterministic decision and explanation; model response retained separately for research; safe fallback on provider failure |

The guarded mode lets us study model reasoning without allowing a model failure to weaken the release gate.

## Quick start on Windows

```powershell
cd C:\Users\ishan\release-truth

py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r .\requirements-dev.txt
```

### 1. No-LLM deterministic baseline

```powershell
python .\src\release_truth_agent.py `
  --provider ollama `
  --decision-mode deterministic `
  --evidence .\evidence\linked_hydradb_results.json
```

Expected decision:

```text
CRITICAL / NO-GO
```

### 2. Local Ollama + Qwen baseline

Confirm Ollama is running and the model is available:

```powershell
ollama list
ollama pull qwen3.5:4b
```

Then run the complete local demo:

```powershell
.\scripts\run_qwen_demo.ps1
```

The script warms the model with thinking disabled, runs the deterministic baseline, runs the guarded Ollama/Qwen verdict, and executes the regression tests.

A verified local run on **2026-09-05** produced:

```text
Ollama warm-up response: READY
Deterministic baseline: CRITICAL / NO-GO
Guarded qwen3.5:4b verdict: CRITICAL / NO-GO
model_agrees_with_baseline: true
4 passed
```

Read the [verified local baseline run record](docs/VERIFIED_BASELINE_RUN_2026-09-05.md).

### 3. Raw model evaluation

```powershell
python .\src\release_truth_agent.py `
  --provider ollama `
  --decision-mode model `
  --evidence .\evidence\linked_hydradb_results.json
```

This mode is intended for thesis evaluation of model decision quality.

## Source-ablation experiment

The HydraDB kill shot is now reproducible as an experiment:

```powershell
$env:PYTHONPATH="src"
python .\scripts\run_ablation.py --provider deterministic --decision-mode deterministic
python .\scripts\run_ablation.py --provider ollama --decision-mode model
python .\scripts\run_ablation.py --provider ollama --decision-mode guarded
```

The experiment evaluates:

1. Linear + GitHub;
2. Linear only;
3. GitHub only.

Expected deterministic behavior:

| Evidence scope | Risk | Recommendation |
|---|---|---|
| Linear + GitHub contradiction | CRITICAL | NO-GO |
| Linear only | MEDIUM | REVIEW |
| GitHub blocker only | HIGH | NO-GO |

The safety baseline deliberately prevents a single-source GO decision.

## Optional hosted providers

Copy `.env.example` to `.env` and populate only the provider you want to test.

### Gemini

```powershell
python .\src\release_truth_agent.py --provider gemini --decision-mode model
```

### OpenAI

```powershell
python .\src\release_truth_agent.py --provider openai --decision-mode model
```

### Pipeshift

```powershell
python .\src\release_truth_agent.py --provider pipeshift --decision-mode model
```

Pipeshift is preserved through the same OpenAI-compatible provider interface but is no longer required for the project to run.

## Tests

```powershell
pytest
```

The original four deterministic regression cases verify:

- cross-source contradiction → `CRITICAL / NO-GO`;
- Linear-only evidence → `MEDIUM / REVIEW`;
- GitHub blocker only → `HIGH / NO-GO`;
- both required sources with no blocker → `LOW / GO`.

The current suite also tests explicit linkage, mixed releases, unresolved delivery, provider failures, invalid schema and separation of model claims from operational evidence. See the checkpoint above.

## Demonstrated live evidence

### HydraDB

Linear and GitHub were synchronized into the shared collection:

```text
default-tenant / release-truth-demo
```

Read the full [HydraDB kill-shot walkthrough](docs/HYDRADB_KILL_SHOT.md).

![Full HydraDB cross-source result](docs/screenshots/06-hydradb-full-cross-source-result.png)

![HydraDB GitHub-only kill shot](docs/screenshots/07-hydradb-kill-shot-github-only.png)

![HydraDB Linear-only kill shot](docs/screenshots/08-hydradb-kill-shot-linear-only.png)

### InsForge

InsForge was verified as a live control and audit plane with:

- active intent profile `release-truth-v1`;
- required sources `Linear` and `GitHub`;
- versioned policy rules;
- a live `REL-6` `CRITICAL / NO-GO` audit record.

Read the [InsForge control-plane walkthrough](docs/INSFORGE_CONTROL_PLANE.md).

![InsForge live intent profile](docs/screenshots/10-insforge-live-intent-profile.png)

![InsForge live audit run](docs/screenshots/11-insforge-live-audit-run.png)

## Provider-independent code structure

```text
src/
  release_truth_agent.py
  releasetruth/
    __init__.py
    agent.py
    decision.py
    models.py
    prompts.py
    providers/
      __init__.py
      base.py
      factory.py
      ollama.py
      gemini.py
      openai_compatible.py
scripts/
  run_ablation.py
  run_qwen_demo.ps1
tests/
  test_decision.py
docs/
  THESIS_INFERENCE_ARCHITECTURE.md
  THESIS_EXPERIMENT_PLAN.md
  VERIFIED_BASELINE_RUN_2026-09-05.md
  release-truth-thesis-architecture.svg
  HYDRADB_KILL_SHOT.md
  INSFORGE_CONTROL_PLANE.md
  PROJECT_DESCRIPTION.md
  UPGRADE_ROADMAP.md
evidence/
  sample_hydradb_results.json
```

## Research questions ReleaseTruth can support

ReleaseTruth can be used to study:

- single-source versus multi-source evidence;
- false-ready and false-block rates;
- LLM agreement with deterministic release policy;
- local versus hosted model consistency;
- structured-output reliability;
- provider-to-provider variance;
- latency and inference cost;
- policy sensitivity;
- evidence groundedness and provenance completeness.

## Historical hackathon integrations

The repository retains the original HydraDB, InsForge, RocketRide, and Pipeshift artifacts because they document the evolution of the prototype. The thesis implementation does **not** require Pipeshift credits or RocketRide availability to remain reproducible.

## Core principle

> **Do not release because one system says Done. Release when the evidence agrees.**
