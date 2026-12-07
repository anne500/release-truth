# 🎯 ReleaseTruth completion tracker

Updated: 2026-12-05. This is the current completion checklist. The older roadmap and issues remain historical planning references; an unchecked issue alone is not evidence that no implementation exists.

[🔥 Project home](../README.md) · [🎨 Visual guide](VISUAL_GUIDE.md)

![ReleaseTruth completion map with explicit status labels.](assets/completion-map.svg)

## ✅ Existing evidence to preserve

- September baseline: Ollama/Qwen and deterministic CRITICAL / NO-GO; four original regression tests.
- September source ablation and InsForge audit records, screenshots, JSON, and SQL remain historical evidence.
- Provider-independent implementation and GitHub Actions already exist.
- Historical ablation demonstrated correction of over-escalation, not a measured reduction in false-ready outcomes.
- Never overwrite original fixtures or relabel old results as rules-v2 results.

## 📋 Completion requirements

**Status legend:** 🟢 **Complete** = implemented and verified for the stated checkpoint · 🟡 **Partial** = some work exists, acceptance gaps remain · ⚪ **Pending** = required work is not yet completed.

**At a glance:** 🟢 **2 complete** · 🟡 **8 partial** · ⚪ **5 pending**. These are checklist counts, not percentages of effort or overall project completion. Complete rows describe the checkpoint merged into `main` through [PR #7](https://github.com/anne500/release-truth/pull/7).

| Work | Status | Acceptance evidence |
|---|---|---|
| Scope reconciliation | 🟡 **Partial** | This tracker defines scope; reconcile older issue checkboxes as each acceptance criterion is verified |
| Release/item matching | 🟢 **Complete: rules-v2** | Explicit IDs; unrelated Done item cannot create contradiction; mixed/unlinked bundles REVIEW |
| Guarded failure handling | 🟢 **Complete: checkpoint** | Transport/configuration/JSON/schema failures preserve baseline; raw-model failures remain failures |
| Explanation grounding | 🟡 **Partial** | Operational explanation remains deterministic; model claims retained separately and still need factual-support evaluation |
| Freshness and richer evidence policy | 🟡 **Partial** | [Research v3](RESEARCH_POLICY_V3.md) implements fixed-clock freshness, declared inventory and conflicts offline; human validation and operational integration remain |
| Labeled dataset | 🟡 **Partial** | [30 draft scenarios](../evaluation/SCENARIO_REGISTER.md), four scopes each; labels and rationales are AI-authored, independent review pending |
| Experiment runner | 🟡 **Partial** | Versioned offline runner covers 120 conditions; a separate [Qwen pilot runner](RESEARCH_MODEL_PILOT.md) now records actual requests/results. Local pilot execution, reviewed-label batch evaluation and repetitions remain |
| Evaluation report | ⚪ **Pending** | Accuracy, precision/recall/F1, false-ready/false-block denominators, confusion matrices, grounding, schema validity, repeatability, latency and limitations |
| Runtime retrieval | 🟡 **Partial** | CLI HTTP helper exists; normalize real responses, validate links/provenance/freshness, verify live or seeded retrieval end to end |
| Policy and persistence | 🟡 **Partial** | Historical InsForge records exist; runtime policy loading, automatic immutable snapshots, access controls and idempotency still need implementation/verification |
| API and Command Center | ⚪ **Pending** | Release selection, analysis, evidence, rule trace, scope toggles, history, policy editor, honest mode badges |
| Safe remediation | ⚪ **Pending** | Evidence-linked drafts, dry run, explicit approval before external writes, audited outcomes and duplicate prevention |
| Tests and CI | 🟡 **Partial** | 72 offline tests across core, research policy and pilot runner in development; Windows previously verified 55 at 7478365. 120/120 development conditions match draft labels. Integration/contract/mutation tooling, lint/type/secret checks and instrumentation remain |
| Public release | ⚪ **Pending** | Reproducible seeded URL, frontend/backend, clean-checkout instructions, missing-service behavior, videos and v1.0.0 tag |
| Thesis evidence package | ⚪ **Pending** | Research-question/metric/artifact matrix, findings and limitations, final report material and Google Slides with speaker notes |

## 🔗 Mapping to existing plans

| GitHub issue | Roadmap phases | Current interpretation |
|---|---|---|
| #1 Core | 1 | Core exists; broaden dataset and policy handling |
| #2 Retrieval | 2 | Preserve ablation; complete runtime retrieval verification |
| #3 UI | 3 | Command Center still pending |
| #4 InsForge | 4 | Historical audit evidence is not proof of automatic runtime persistence |
| #5 Providers/orchestration | 5–6 | Provider abstraction exists; Pipeshift and RocketRide optional under current thesis scope |
| #6 Completion | 7–9 | Actions, evaluation, hardening, deployment and media remain partly or fully pending |

The current README supersedes the older requirement for mandatory Pipeshift/RocketRide execution. Hosted-provider comparison is needed to test H3; otherwise report H3 as untested. Neither optional platform blocks local reproducibility.

## ▶ Next order

1. ✅ PR #7 merged after its latest CI passed; core fixes, visual identity and research preparation are now on `main`.
2. Review the [versioned policy](RESEARCH_POLICY_V3.md) and [30-case protocol](../evaluation/PROTOCOL_V1.md); collect independent ratings before model experiments.
3. Integrate the reviewed research policy into model/guarded execution, then run versioned experiments and publish an evidence matrix and failure analysis.
4. Complete runtime retrieval, policy and audit persistence.
5. Complete API/UI, actions, deployment, media and release acceptance criteria.

No fresh Ollama or hosted-model experiment was run for this checkpoint. Offline tests are engineering checks, not the 30-scenario research evaluation.

## 🧪 Research preparation checkpoint

[Verification](verification/RESEARCH_PREPARATION_20261205.md) · [Protocol](../evaluation/PROTOCOL_V1.md) · [Draft-label-free review inputs](../evaluation/review-inputs-v1.json) · [Blank ratings](../evaluation/review-ratings-v1.csv)

The research-v3 path is opt-in and offline. The default CLI remains rules-v2. No new model experiment or human rating is claimed.
