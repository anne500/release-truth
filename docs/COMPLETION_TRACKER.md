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

**At a glance:** 🟢 **2 complete** · 🟡 **6 partial** · ⚪ **7 pending**. These are checklist counts, not percentages of effort or overall project completion. Complete rows describe the current branch checkpoint; PR #7 is not yet merged.

| Work | Status | Acceptance evidence |
|---|---|---|
| Scope reconciliation | 🟡 **Partial** | This tracker defines scope; reconcile older issue checkboxes as each acceptance criterion is verified |
| Release/item matching | 🟢 **Complete: rules-v2** | Explicit IDs; unrelated Done item cannot create contradiction; mixed/unlinked bundles REVIEW |
| Guarded failure handling | 🟢 **Complete: checkpoint** | Transport/configuration/JSON/schema failures preserve baseline; raw-model failures remain failures |
| Explanation grounding | 🟡 **Partial** | Operational explanation remains deterministic; model claims retained separately and still need factual-support evaluation |
| Freshness and richer evidence policy | ⚪ **Pending** | Timestamps, stale/contradictory evidence rules, policy-relevant perturbations and tests |
| Labeled dataset | ⚪ **Pending** | At least 30 scenarios: 10 contradiction, 10 clean, 5 incomplete, 5 ambiguous/adversarial; labels and rationales reviewed independently of model outputs |
| Experiment runner | 🟡 **Partial** | Existing ablation runner; add dataset batches, empty-source condition, repeats, raw responses, policy/model/prompt versions |
| Evaluation report | ⚪ **Pending** | Accuracy, precision/recall/F1, false-ready/false-block denominators, confusion matrices, grounding, schema validity, repeatability, latency and limitations |
| Runtime retrieval | 🟡 **Partial** | CLI HTTP helper exists; normalize real responses, validate links/provenance/freshness, verify live or seeded retrieval end to end |
| Policy and persistence | 🟡 **Partial** | Historical InsForge records exist; runtime policy loading, automatic immutable snapshots, access controls and idempotency still need implementation/verification |
| API and Command Center | ⚪ **Pending** | Release selection, analysis, evidence, rule trace, scope toggles, history, policy editor, honest mode badges |
| Safe remediation | ⚪ **Pending** | Evidence-linked drafts, dry run, explicit approval before external writes, audited outcomes and duplicate prevention |
| Tests and CI | 🟡 **Partial** | 24 offline tests at this checkpoint; integration/contract/mutation coverage, lint/type/secret checks and instrumentation remain |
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

1. Review and merge the rules-v2 checkpoint after CI passes.
2. Define freshness/policy semantics and freeze the 30-scenario protocol before model experiments.
3. Run versioned experiments and publish an evidence matrix and failure analysis.
4. Complete runtime retrieval, policy and audit persistence.
5. Complete API/UI, actions, deployment, media and release acceptance criteria.

No fresh Ollama or hosted-model experiment was run for this checkpoint. Offline tests are engineering checks, not the 30-scenario research evaluation.
