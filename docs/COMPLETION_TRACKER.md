# 🎯 ReleaseTruth completion tracker

Updated: 2026-12-11. This is the current completion checklist. The older roadmap and issues remain historical planning references; an unchecked issue alone is not evidence that no implementation exists.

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

**At a glance:** 🟢 **2 complete** · 🟡 **10 partial** · ⚪ **3 pending**. These are checklist counts, not percentages of effort or overall project completion. Complete rows describe the checkpoint merged into `main` through [PR #7](https://github.com/anne500/release-truth/pull/7).

| Work | Status | Acceptance evidence |
|---|---|---|
| Scope reconciliation | 🟡 **Partial** | This tracker defines scope; reconcile older issue checkboxes as each acceptance criterion is verified |
| Release/item matching | 🟢 **Complete: rules-v2** | Explicit IDs; unrelated Done item cannot create contradiction; mixed/unlinked bundles REVIEW |
| Guarded failure handling | 🟢 **Complete: checkpoint** | Transport/configuration/JSON/schema failures preserve baseline; raw-model failures remain failures |
| Explanation grounding | 🟡 **Partial** | Operational explanation remains deterministic; [pilot inspection](verification/QWEN_ABLATION_20261210.md) found invalid citations and unsupported model claims; [Citation boundary v1](verification/CITATION_BOUNDARY_V1.md) verified on archived replay and two new calls; semantic grounding and independent factual-support review remain |
| Freshness and richer evidence policy | 🟡 **Partial** | [Research v3](RESEARCH_POLICY_V3.md) implements fixed-clock freshness, declared inventory and conflicts offline; human validation and operational integration remain |
| Labeled dataset | 🟡 **Partial** | [30 draft scenarios](../evaluation/SCENARIO_REGISTER.md), four scopes each; labels and rationales are AI-authored, independent review pending |
| Experiment runner | 🟡 **Partial** | Versioned offline runner covers 120 conditions; a separate [Qwen pilot runner](RESEARCH_MODEL_PILOT.md) now records actual requests/results. [Twelve-call bounded pilot](verification/BOUNDED_PILOT_SUBMISSION_20261210.md) preserved across three scenarios and six conditions; reviewed-label batch evaluation and repetitions remain |
| Evaluation report | 🟡 **Partial** | [Bounded pilot report](verification/BOUNDED_PILOT_SUBMISSION_20261210.md) includes decisions, citation failures, explicit denominators and timing limitations; independent labels, full metrics and repetitions remain |
| Runtime retrieval | 🟡 **Partial** | CLI HTTP helper exists; normalize real responses, validate links/provenance/freshness, verify live or seeded retrieval end to end |
| Policy and persistence | 🟡 **Partial** | Historical InsForge records exist; runtime policy loading, automatic immutable snapshots, access controls and idempotency still need implementation/verification |
| API and Command Center | ⚪ **Pending** | Release selection, analysis, evidence, rule trace, scope toggles, history, policy editor, honest mode badges |
| Safe remediation | ⚪ **Pending** | Evidence-linked drafts, dry run, explicit approval before external writes, audited outcomes and duplicate prevention |
| Tests and CI | 🟡 **Partial** | 82 offline tests passed on Windows at bf97553 (user transcript), including ten citation-boundary cases; GitHub CI passed at b526042. 120/120 development conditions match draft labels. Integration/contract/mutation tooling, lint/type/secret checks and instrumentation remain |
| Public release | ⚪ **Pending** | Reproducible seeded URL, frontend/backend, clean-checkout instructions, missing-service behavior, videos and v1.0.0 tag |
| Thesis evidence package | 🟡 **Partial** | [Comparative evidence matrix and slide-ready content](verification/BRI_COMPARATIVE_EVIDENCE_20261211.md) complete for bounded submission;  [Evidence matrix, Final Update paragraph and slide content/notes](verification/BOUNDED_PILOT_SUBMISSION_20261210.md) prepared; final report and Google Slides integration remain |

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
2. Policy approved; [RT-002 guided ratings](verification/RT002_GUIDED_REVIEW.md) confirmed. Independent ratings remain pending and are distinct from guided review.
3. [Bounded live pilot](verification/BOUNDED_PILOT_SUBMISSION_20261210.md) complete: 12 calls, three scenarios, six conditions. Integrate the evidence matrix and findings into the submission. Independent review and broader repeated evaluation remain.
4. ✅ [Citation boundary v1](verification/CITATION_BOUNDARY_V1.md): 12 researcher ratings (96/116, non-blinded), 12-response replay (10 abstentions), two targeted live structural passes with semantic errors retained, five exact-byte evidence files. Independent second review remains pending. [Comparative ReleaseTruth and Home Assistant evidence matrix](verification/BRI_COMPARATIVE_EVIDENCE_20261211.md) prepared for the Final Update and slides; actual report and slide integration remain pending.
5. Complete runtime retrieval, policy and audit persistence.
6. Complete API/UI, actions, deployment, media and release acceptance criteria.

Fresh Ollama runs cover RT-001 across four scopes and RT-011/RT-028 with full evidence: 12 schema-valid calls, raw-mode full decision agreement 2/6 and guarded agreement 6/6 by construction. Ten model responses contained invalid citation IDs. Independent factual-support review remains. This is not the 30-scenario research evaluation; no hosted-provider comparison is claimed.

## 🧪 Research preparation checkpoint

[Verification](verification/RESEARCH_PREPARATION_20261205.md) · [Protocol](../evaluation/PROTOCOL_V1.md) · [Draft-label-free review inputs](../evaluation/review-inputs-v1.json) · [Blank ratings](../evaluation/review-ratings-v1.csv)

The research-v3 policy is opt-in; its separate Ollama pilot path has now been exercised. The default CLI remains rules-v2. The frozen preparation artifacts describe the earlier checkpoint. Later evidence: [policy approval](verification/RESEARCH_POLICY_APPROVAL.md), [guided RT-002 review](verification/RT002_GUIDED_REVIEW.md), and [live pilot](verification/QWEN_PILOT_20261210.md), [source ablation](verification/QWEN_ABLATION_20261210.md), and [submission summary](verification/BOUNDED_PILOT_SUBMISSION_20261210.md).
