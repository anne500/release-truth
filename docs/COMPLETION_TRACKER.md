# 🎯 ReleaseTruth completion tracker

Updated: 2026-12-12 (December 11 engineering verification and V2 academic deliverables). This is the current completion checklist. The older roadmap and issues remain historical planning references; an unchecked issue alone is not evidence that no implementation exists.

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

**At a glance:** 🟢 **2 complete** · 🟡 **10 partial** · ⚪ **3 pending**. These are checklist counts, not percentages of effort or overall project completion. These broad product acceptance categories remain unchanged; completed bounded research milestones are tracked separately below. Core acceptance was verified through [PR #7](https://github.com/anne500/release-truth/pull/7).

| Work | Status | Acceptance evidence |
|---|---|---|
| Scope reconciliation | 🟡 **Partial** | This tracker defines scope; reconcile older issue checkboxes as each acceptance criterion is verified |
| Release/item matching | 🟢 **Complete: rules-v2** | Explicit IDs; unrelated Done item cannot create contradiction; mixed/unlinked bundles REVIEW |
| Guarded failure handling | 🟢 **Complete: checkpoint** | Transport/configuration/JSON/schema failures preserve baseline; raw-model failures remain failures |
| Explanation grounding | 🟡 **Partial** | Operational explanation remains deterministic; [pilot inspection](verification/QWEN_ABLATION_20261210.md) found invalid citations and unsupported model claims; [Citation boundary v1](verification/CITATION_BOUNDARY_V1.md) verified on archived replay and two new calls; semantic grounding and independent factual-support review remain |
| Freshness and richer evidence policy | 🟡 **Partial** | [Research v3](RESEARCH_POLICY_V3.md) implements fixed-clock freshness, declared inventory and conflicts offline; human validation and operational integration remain |
| Labeled dataset | 🟡 **Partial** | [30 draft scenarios](../evaluation/SCENARIO_REGISTER.md), four scopes each; labels and rationales are AI-authored, independent review pending |
| Experiment runner | 🟡 **Partial** | Versioned offline runner covers 120 conditions; a separate [Qwen pilot runner](RESEARCH_MODEL_PILOT.md) now records actual requests/results. [Twelve-call bounded pilot](verification/BOUNDED_PILOT_SUBMISSION_20261210.md) preserved across three scenarios and six conditions; [Repeated-evaluation runner](verification/REPEATED_EVALUATION_HANDOFF_20261211.md) merged via [PR #11](https://github.com/anne500/release-truth/pull/11); offline plan verified (720 new calls per provider, 0 executed); locked independent labels and actual live batch execution remain |
| Evaluation report | 🟡 **Partial** | [Bounded pilot report](verification/BOUNDED_PILOT_SUBMISSION_20261210.md) includes decisions, citation failures, explicit denominators and timing limitations; [Archive audit and handoff](verification/REPEATED_EVALUATION_HANDOFF_20261211.md) recomputed model-only and guarded results separately; independent labels, full live metrics and scenario-clustered analysis remain |
| Runtime retrieval | 🟡 **Partial** | CLI HTTP helper exists; [Home Assistant evidence interface](verification/HOME_ASSISTANT_EVIDENCE_INTERFACE_V1.md) admits two actual CI snapshots offline, both REVIEW for missing Linear evidence; recurring retrieval, live cross-source integration and end-to-end verification remain |
| Policy and persistence | 🟡 **Partial** | Historical InsForge records exist; runtime policy loading, automatic immutable snapshots, access controls and idempotency still need implementation/verification |
| API and Command Center | ⚪ **Pending** | Release selection, analysis, evidence, rule trace, scope toggles, history, policy editor, honest mode badges |
| Safe remediation | ⚪ **Pending** | Evidence-linked drafts, dry run, explicit approval before external writes, audited outcomes and duplicate prevention |
| Tests and CI | 🟡 **Partial** | 97 engineering tests passed in 1.57 s on Windows at 9f32484 ([local transcript record](verification/REPEATED_EVALUATION_HANDOFF_20261211.md#-windows-local-acceptance-december-11-2026)) and in 1.15 s in [PR #11 CI](https://github.com/anne500/release-truth/actions/runs/48853902570) at eae8b91, including nine Home Assistant interface checks and six repeated-runner tests added since the 82-test checkpoint. 120/120 development conditions match draft labels. 720-call offline plan passed with zero inference calls. Integration/contract/mutation tooling, lint/type/secret checks and instrumentation remain |
| Public release | ⚪ **Pending** | Reproducible seeded URL, frontend/backend, clean-checkout instructions, missing-service behavior, videos and v1.0.0 tag |
| Thesis evidence package | 🟡 **Partial** | [Comparative evidence matrix and slide-ready content](verification/BRI_COMPARATIVE_EVIDENCE_20261211.md) complete for bounded submission;  [Evidence matrix, Final Update paragraph and slide content/notes](verification/BOUNDED_PILOT_SUBMISSION_20261210.md) prepared; [Latest research handoff](verification/REPEATED_EVALUATION_HANDOFF_20261211.md) and real CI interface findings available; Fall 2026 cumulative Final Report V2 and matching presentation/notes prepared; final review, submission, presentation delivery, and full thesis validation not confirmed |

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

## 🎓 December 11 bounded research milestones

| Milestone | Status | Evidence |
|---|---|---|
| Policy assumptions and guided RT-002 review | 🟢 Complete (guided, not independent) | [Approval](verification/RESEARCH_POLICY_APPROVAL.md), [RT-002](verification/RT002_GUIDED_REVIEW.md) |
| Frozen synthetic conformance | 🟢 120/120 | [Protocol](../evaluation/PROTOCOL_V1.md) |
| Original live pilot | 🟢 12 calls, six conditions | [Bounded pilot](verification/BOUNDED_PILOT_SUBMISSION_20261210.md) |
| Citation boundary | 🟢 12-response replay, 10 abstentions; 2 additional live calls | [Citation report](verification/CITATION_BOUNDARY_V1.md) |
| Researcher explanation ratings | 🟢 12 original responses rated, non-blinded | [Aggregate record](verification/CITATION_BOUNDARY_V1.md) |
| Archive audit | 🟢 14/14 recorded live responses present | [Audit](verification/REPEATED_EVALUATION_HANDOFF_20261211.md) |
| Real Home Assistant evidence interface | 🟢 Two CI snapshots, offline policy replay | [Interface](verification/HOME_ASSISTANT_EVIDENCE_INTERFACE_V1.md) |
| Repeated-evaluation implementation | 🟢 Offline verified and merged | [PR #11](https://github.com/anne500/release-truth/pull/11), [CI](https://github.com/anne500/release-truth/actions/runs/48853902570) |
| Full repeated live evaluation | ⚪ Not executed | 720 new calls per provider after reviewed labels |
| Independent scenario labeling | ⚪ 120 conditions per reviewer outstanding | [Blank review materials](../evaluation/review-ratings-v1.csv) |
| Explanation review and adjudication | 🟡 2 new researcher ratings and 14 independent ratings outstanding | [Handoff](verification/REPEATED_EVALUATION_HANDOFF_20261211.md) |
| Final report evidence package | 🟢 Prepared for bounded submission | [Comparative matrix](verification/BRI_COMPARATIVE_EVIDENCE_20261211.md), [Handoff](verification/REPEATED_EVALUATION_HANDOFF_20261211.md) |

## 📘 Fall 2026 academic delivery checkpoint (December 12, 2026)

| Deliverable | Status | Scope |
|---|---|---|
| Final Project Report V2 | 🟢 Prepared | 23-page PDF, cumulative research history, all 12 Darsh Shah tutorial-based projects and extensions, ReleaseTruth, both Home Assistant demonstrations and PX4 |
| Final Presentation V2 | 🟢 Prepared | 25-slide PDF and editable PPTX with 25 corresponding notes slides; native Google Slides import not confirmed |
| Private Speaker Notes V2 | 🟢 Prepared | 11-page PDF; all 25 slides and advisor preparation; private, not published here |
| Final review, submission and presentation delivery | 🟡 Not confirmed | Academic delivery is separate from implementation verification |

The V2 artifacts were generated in the doctoral deliverable workflow; their page/slide counts were checked on December 12. They remain outside this public repository. The research evidence underlying them remains linked here. No new independent labels, live model calls, product release, or production-readiness results are implied.

Related research: [Project 5 initial human review and comparison](https://github.com/anne500/document-rag-qa-agent/blob/main/guides/PROJECT5_FINAL_HANDOFF.md) (seven fixed-context cases, 25/28 initial dimension labels matched; unresolved rubric and reviewer-procedure limitations); [PX4 December 11 baseline](https://github.com/anne500/px4-bri-demo/blob/main/docs/BASELINE_CHECKPOINT_20261211.md) (179/179 serial regression tests, 24 initial failures recovered, disarmed SITL; no GenAI comparison or physical flight). These are separate projects, not new ReleaseTruth evaluation observations.

## ▶ Next order

1. V2 report, slides and private notes prepared with bounded findings. Complete final academic review and confirm delivery. Preserve all original records; do not present guarded agreement as model accuracy.
2. Lock independent scenario ratings and explanation reviews, preserve dissent and adjudicate or version changes before full live execution.
3. Verify actual Ollama batch execution using the frozen runner; perform 720 new calls per provider, then scenario-clustered analysis, source-loss analysis and human grounding assessment. Hosted comparison and held-out evaluation remain separate.
4. Complete recurring runtime retrieval, policy and immutable audit persistence.
5. Complete API/UI, safe actions, deployment, media and release acceptance criteria.

Original prompt: 12 schema-valid calls; model-only exact decision agreement 2/6 versus guarded final 6/6 by construction; 10/12 invalid citation IDs. Separate amended-prompt experiment: two structural citation passes, with semantic errors retained. No reduction in false-ready rate was demonstrated. No independent accuracy or production readiness claim. The 720-call plan is not a completed model experiment.

## 🧪 Research preparation checkpoint

[Verification](verification/RESEARCH_PREPARATION_20261205.md) · [Protocol](../evaluation/PROTOCOL_V1.md) · [Draft-label-free review inputs](../evaluation/review-inputs-v1.json) · [Blank ratings](../evaluation/review-ratings-v1.csv)

The research-v3 policy is opt-in; its separate Ollama pilot path has now been exercised. The default CLI remains rules-v2. The frozen preparation artifacts describe the earlier checkpoint. Later evidence: [policy approval](verification/RESEARCH_POLICY_APPROVAL.md), [guided RT-002 review](verification/RT002_GUIDED_REVIEW.md), and [live pilot](verification/QWEN_PILOT_20261210.md), [source ablation](verification/QWEN_ABLATION_20261210.md), and [submission summary](verification/BOUNDED_PILOT_SUBMISSION_20261210.md).
