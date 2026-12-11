# 🔥 ReleaseTruth

> **Truth before release.** Built from the **Agents You Love 2 hackathon** into a research artifact for Build, Release, and Integration (BRI) engineering.

![ReleaseTruth overview: understand cross-system evidence, inspect the safety checkpoint, and investigate release decisions.](docs/assets/readme-overview.svg)

[![CI](https://github.com/anne500/release-truth/actions/workflows/ci.yml/badge.svg)](https://github.com/anne500/release-truth/actions/workflows/ci.yml)
![Origin](https://img.shields.io/badge/Origin-Agents_You_Love_2-FF6500)
![Core](https://img.shields.io/badge/Core-rules--v2-829900)
![Inference](https://img.shields.io/badge/Inference-Ollama_%2B_Qwen-51745E)
![Status](https://img.shields.io/badge/Status-Research_in_progress-9A6A12)

ReleaseTruth checks whether delivery claims agree with engineering evidence. It produces an auditable **GO**, **REVIEW**, or **NO-GO** recommendation, while keeping the model's research response separate from the operational decision in guarded mode.

<a id="explore"></a>
## 🧭 Explore ReleaseTruth

[🔥 Hackathon origin](#origin) · [✨ Contributions](#contributions) · [🗺️ Completion map](#roadmap) · [🛡️ Architecture](#architecture) · [🚀 Run it](#setup) · [🧪 Verification](#verification) · [📸 Evidence gallery](#evidence) · [🎓 Research](#research) · [🎨 Visual identity](VISUAL_STYLE.md)

| 💡 Understand in 60 seconds | 🔎 Inspect the implementation | 🎓 Follow the research |
|---|---|---|
| Read the example below and the guarded workflow | Run the linked fixture and inspect [core safety checks](docs/verification/CORE_SAFETY_20261205.md) | Read the [experiment plan](docs/THESIS_EXPERIMENT_PLAN.md) and [completion tracker](docs/COMPLETION_TRACKER.md) |

## 🔥 The contradiction that started it

| Delivery claim | Engineering evidence | ReleaseTruth response |
|---|---|---|
| 📋 Linear: **Done** | 🐙 GitHub: **Open release blocker** | 🛑 **CRITICAL / NO-GO**, when the records refer to the same release item |

**The link matters.** A Done claim for one item does not establish a contradiction with another item's blocker. The current core requires explicit release and item IDs; unlinked or mixed-release bundles return REVIEW.

<a id="origin"></a>
## 🔥 Agents You Love 2 origin

ReleaseTruth began as a prototype for [**Agents You Love 2: Hackathon**](https://www.aivalley.io/events/agents-you-love-2-hackathon), held on **July 28, 2026, in San Francisco**. Its original cross-system demonstration combined Linear, GitHub, HydraDB, InsForge, RocketRide, and Pipeshift artifacts. It now develops that foundation into a reproducible study of GenAI-assisted release decisions.

This is an independent hackathon project, not part of the Darsh Shah tutorial series. Its **charcoal, vivid orange, white, and lime-accent** identity takes inspiration from the [event poster](https://www.aivalley.io/events/agents-you-love-2-hackathon). This is a ReleaseTruth adaptation, not an official event brand specification.

<a id="contributions"></a>
## ✨ From hackathon prototype to research artifact

| Origin | Capability | Contribution | Evidence |
|---|---|---|---|
| 🔥 Hackathon foundation | Cross-system contradiction | Compare a delivery claim with engineering blockers | [HydraDB walkthrough](docs/HYDRADB_KILL_SHOT.md) |
| 🌿 Recorded baseline | Local inference and audit | Ollama/Qwen baseline and InsForge audit record | [Baseline](docs/VERIFIED_BASELINE_RUN_2026-09-05.md) · [Audit](docs/VERIFIED_INSFORGE_QWEN_AUDIT_2026-09-05.md) |
| 🔬 Recorded experiment | Source ablation | Compare both-source and single-source conditions | [September results](docs/VERIFIED_SOURCE_ABLATION_RUN_2026-09-05.md) |
| 🛡️ Implemented checkpoint | Core safety | Explicit evidence links, guarded fallback, separate model response | [Rules-v2 verification](docs/verification/CORE_SAFETY_20261205.md) |
| 🧭 Planned completion | Evaluation and application | Larger dataset, runtime integration, dashboard and public release | [Completion tracker](docs/COMPLETION_TRACKER.md) |

> [!IMPORTANT]
> **Evidence has a version.** September results describe rules-v1. Current defaults use a separately annotated linked fixture for rules-v2. Original fixtures and results remain unchanged. The core checkpoint is not a completed 30-scenario research evaluation.

<a id="roadmap"></a>
## 🗺️ The completion map

![Completion map: historical evidence preserved, current core implemented, broader evaluation and application delivery still pending.](docs/assets/completion-map.svg)

**Status key:** ✅ Implemented or recorded · 🟡 Partial · 🧭 Pending. Status words accompany color throughout the project.

The [completion tracker](docs/COMPLETION_TRACKER.md) is the current work list. The [original upgrade roadmap](docs/UPGRADE_ROADMAP.md) preserves the earlier plan. Pipeshift and RocketRide are now optional; local reproducibility does not depend on their availability.

<a id="architecture"></a>
## 🛡️ How the current core works

![Guarded workflow: linked evidence enters deterministic policy, then a provider attempt; success retains separate model output and failure returns a degraded baseline.](docs/assets/guarded-workflow.svg)

| Mode | Final decision | Model response | Intended use |
|---|---|---|---|
| ⚙️ `deterministic` | Policy rules | No model call | Reproducible baseline |
| 🔬 `model` | Raw model output | Authoritative for this research mode | Measure model behavior; failures remain failures |
| 🛡️ `guarded` | Policy rules | Stored separately as `model_verdict` | Operational baseline with research comparison |

On a handled provider failure, guarded mode returns `degraded: true` and the deterministic verdict. Successful model text is retained for evaluation; it is not certified as factually supported.

<details>
<summary>🏛️ Historical and target integration architecture</summary>

![Historical thesis integration architecture; runtime integration is still partial.](docs/release-truth-thesis-architecture.svg)

This earlier diagram describes the integration direction. It does not establish that runtime policy loading, automatic audit persistence, or every hosted integration is complete. See the [inference architecture](docs/THESIS_INFERENCE_ARCHITECTURE.md) and current tracker for boundaries.

</details>

<a id="setup"></a>
## 🚀 Run ReleaseTruth on Windows

### 🧰 Prepare the environment

From your local repository:

```powershell
cd C:\Users\ishan\release-truth
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r .\requirements-dev.txt
```

### ⚙️ First run: no model required

```powershell
python .\src\release_truth_agent.py `
  --provider ollama `
  --decision-mode deterministic `
  --evidence .\evidence\linked_hydradb_results.json
```

**Expected:** 🛑 `CRITICAL / NO-GO` for the linked contradiction fixture. The provider option does not trigger inference in deterministic mode.

### 🧠 Local Ollama + Qwen

```powershell
ollama list
ollama pull qwen3.5:4b
.\scripts\run_qwen_demo.ps1
```

The script warms the model, runs deterministic and guarded modes, and executes regression tests. For raw-model evaluation:

```powershell
python .\src\release_truth_agent.py `
  --provider ollama `
  --decision-mode model `
  --evidence .\evidence\linked_hydradb_results.json
```

<details>
<summary>☁️ Optional hosted providers</summary>

Copy `.env.example` to `.env` and populate only the provider you want to test. Keep credentials out of Git.

```powershell
python .\src\release_truth_agent.py --provider gemini --decision-mode model
python .\src\release_truth_agent.py --provider openai --decision-mode model
python .\src\release_truth_agent.py --provider pipeshift --decision-mode model
```

Provider adapters exist; this is not a claim that all providers have been evaluated. Pipeshift is optional.

</details>

<a id="verification"></a>
## 🧪 Verification and results

**December live evidence:** [bounded pilot findings, evidence matrix and original artifacts](docs/verification/BOUNDED_PILOT_SUBMISSION_20261210.md). Twelve calls across three synthetic scenarios and six conditions; all schema-valid. Raw risk/recommendation/rule agreement: 2/6; guarded final agreement: 6/6 by construction. Ten model responses had invalid citation IDs. Independent review and full repeated evaluation remain pending.

**Citation output boundary:** [research-output-v2](docs/RESEARCH_OUTPUT_V2.md) rejects unknown model citation IDs and preserves the original response for research. Factual support still requires review.

**Qwen integration preparation:** [research-v3 pilot runner and Windows instructions](docs/RESEARCH_MODEL_PILOT.md). Its dry run makes zero model calls; the initial engineering pilot is separate from final evaluation.

**New research checkpoint:** [policy v3](docs/RESEARCH_POLICY_V3.md) · [30-case register](evaluation/SCENARIO_REGISTER.md) · [protocol and reviewer materials](evaluation/PROTOCOL_V1.md) · [verification record](docs/verification/RESEARCH_PREPARATION_20261205.md). The opt-in offline evaluator does not change the rules-v2 CLI.

```powershell
python scripts/evaluate_research.py --output evaluation/conformance-v1.json
```

| Checkpoint | Evidence | Boundary |
|---|---|---|
| 🌿 September local baseline | Qwen and deterministic `CRITICAL / NO-GO`; four tests recorded | Historical rules-v1, one golden scenario |
| 🛡️ December core checkpoint | **24 offline tests passed**; deterministic CLI and ablation passed | Engineering verification on Linux, no fresh live-model run |
| 🧪 Research preparation | **30 draft scenarios**, **120/120 offline conditions**, **55 tests passed** | Synthetic development checks; human review and model experiments pending |

```powershell
pytest
$env:PYTHONPATH="src"
python .\scripts\run_ablation.py --provider deterministic --decision-mode deterministic
python .\scripts\run_ablation.py --provider ollama --decision-mode model
python .\scripts\run_ablation.py --provider ollama --decision-mode guarded
```

### 📊 What source removal showed

Historical results for the September `REL-6` fixture:

| Evidence scope | Deterministic | Raw Qwen | Guarded final |
|---|---|---|---|
| 🔗 Linear + GitHub | 🛑 CRITICAL / NO-GO | 🛑 CRITICAL / NO-GO | 🛑 CRITICAL / NO-GO |
| 📋 Linear only | 🟡 MEDIUM / REVIEW | 🛑 HIGH / NO-GO | 🟡 MEDIUM / REVIEW |
| 🐙 GitHub only | 🛑 HIGH / NO-GO | 🛑 CRITICAL / NO-GO | 🛑 HIGH / NO-GO |

**Finding:** guarded mode corrected model over-escalation in this scenario. No false-ready outcome occurred, so this run does not demonstrate a reduction in false-ready rate. [Full interpretation](docs/VERIFIED_SOURCE_ABLATION_RUN_2026-09-05.md) · [Recorded JSON](results/source_ablation_2026-09-05.json)

<a id="evidence"></a>
## 📸 Evidence gallery

These are historical captures, not a live service-status dashboard.

### 🔗 Cross-system evidence

![Historical HydraDB result showing the cross-source contradiction.](docs/screenshots/06-hydradb-full-cross-source-result.png)

[Read the HydraDB walkthrough](docs/HYDRADB_KILL_SHOT.md)

<details>
<summary>🔎 Expand the single-source comparisons</summary>

**GitHub-only evidence**

![Historical GitHub-only result.](docs/screenshots/07-hydradb-kill-shot-github-only.png)

**Linear-only evidence**

![Historical Linear-only result.](docs/screenshots/08-hydradb-kill-shot-linear-only.png)

</details>

<details>
<summary>💾 Expand InsForge policy and audit captures</summary>

![Historical InsForge intent profile.](docs/screenshots/10-insforge-live-intent-profile.png)

![Historical InsForge audit record.](docs/screenshots/11-insforge-live-audit-run.png)

[Control-plane walkthrough](docs/INSFORGE_CONTROL_PLANE.md) · [Qwen audit record](docs/VERIFIED_INSFORGE_QWEN_AUDIT_2026-09-05.md)

</details>

## 🗂️ Find the right file

| Area | Start here | Purpose |
|---|---|---|
| ⚙️ Run | [CLI](src/release_truth_agent.py) | Offline fixture or live retrieval helper |
| 🛡️ Decide | [Decision rules](src/releasetruth/decision.py) · [Agent](src/releasetruth/agent.py) | Linked evidence and guarded behavior |
| 🧠 Infer | [Provider adapters](src/releasetruth/providers) | Ollama, Gemini and OpenAI-compatible providers |
| 🧪 Verify | [Tests](tests) · [Checkpoint](docs/verification/CORE_SAFETY_20261205.md) | Safety regressions and verification limits |
| 💾 Reproduce | [Linked fixture](evidence/linked_hydradb_results.json) · [Original fixture](evidence/sample_hydradb_results.json) | Current annotations and preserved historical input |
| 🧭 Complete | [Tracker](docs/COMPLETION_TRACKER.md) | Remaining work and acceptance evidence |
| 🎨 Explore | [Visual guide](docs/VISUAL_GUIDE.md) | Diagrams, color meaning and reading routes |

<a id="research"></a>
## 🎓 Research connection

| Question | Comparison | Evidence still needed |
|---|---|---|
| Does cross-source evidence help? | Full evidence versus source removal | Larger labeled dataset |
| Does guarded mode reduce unsafe GO decisions? | Raw model versus policy-constrained verdict | False-ready cases and explicit denominators |
| Do providers differ? | Same evidence and prompt across providers | Hosted-provider comparison |
| Does explicit policy improve reproducibility? | Policy versions and repeated runs | Policy sensitivity and repeatability measurements |

[Experiment plan](docs/THESIS_EXPERIMENT_PLAN.md) · [Inference architecture](docs/THESIS_INFERENCE_ARCHITECTURE.md) · [Project description](docs/PROJECT_DESCRIPTION.md)

## ⚠️ Current boundaries

- The opt-in research-v3 evaluator checks freshness and declared inventory; the default rules-v2 CLI does not. Actual release inventory completeness and live relationship normalization remain unverified.
- GO applies to supplied matched items under rules-v2; it does not certify a whole real release.
- Runtime policy loading, automatic immutable persistence, the Command Center, and public deployment remain incomplete.
- Original unlinked fixtures return REVIEW under rules-v2. Use the historical commit to reproduce rules-v1 behavior.

## 🔥 The principle

> **Do not release because one system says Done. Release when the evidence agrees.**
