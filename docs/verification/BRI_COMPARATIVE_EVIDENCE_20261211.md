# 🎓 IDS901-3 | Comparative BRI research evidence

**Evidence cutoff:** December 11, 2026 (Pacific).  
**Scope:** ReleaseTruth and two Home Assistant demonstrations for the Final Project Update and presentation.  
**Status:** 🟢 Consolidated for the bounded submission scope. 🟡 Independent evaluation, broader experiments, and production integration remain open.

[Project home](../../README.md) · [Completion tracker](../COMPLETION_TRACKER.md) · [Original bounded pilot](BOUNDED_PILOT_SUBMISSION_20261210.md) · [Citation boundary](CITATION_BOUNDARY_V1.md)

## 🔗 Frozen source checkpoints

| Demonstration | Branch | Evidence checkpoint |
|---|---|---|
| 🔵 Home Assistant BRI Demo #1 | master | [3ba7a17](https://github.com/anne500/home-assistant-bri-demo/tree/3ba7a1742ae322d4241777fafb1d9860519c01a0) |
| 🟣 Home Assistant BRI Config Demo #2 | imports | [2cc893f](https://github.com/anne500/home-assistant-bri-config-demo/tree/2cc893f0ca2c9348fb869bb4d07cecb9eccaca0f) |
| 🟠 ReleaseTruth | main | [d826841](https://github.com/anne500/release-truth/tree/d826841d111afe5cc04316b64a85c8d9544ef30d) |

These are complementary case studies, not a controlled comparison of the same workload or a physically integrated system.

## 🧭 Research relationship

```mermaid
flowchart LR
    A["Home Assistant #1<br/>BRI execution and metrics"] --> D["Conceptual GenAI-assisted<br/>BRI research framework"]
    B["Home Assistant #2<br/>Configuration validation"] --> D
    C["ReleaseTruth<br/>Evidence and decision quality"] --> D
    classDef blue fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef purple fill:#ede9fe,stroke:#7c3aed,color:#2e1065
    classDef orange fill:#ffedd5,stroke:#ea580c,color:#431407
    classDef green fill:#dcfce7,stroke:#16a34a,color:#052e16
    class A blue
    class B purple
    class C orange
    class D green
```

## 📊 Evidence matrix

Legend: 🟢 verified implementation or documented observation; 🟡 bounded or incomplete validation; ⚪ not established. A source link identifies the evidence, not an independent certification.

| Research objective | Observation / metric | Evidence and reproducibility | Boundary / remaining gap |
|---|---|---|---|
| 🟢 BRI execution | Home Assistant #1: integration, build, test, release and policy stages plus agent analysis | [Workflow](https://github.com/anne500/home-assistant-bri-demo/blob/3ba7a1742ae322d4241777fafb1d9860519c01a0/.github/workflows/bri-multi-agent.yml) | CI jobs and scripts, not autonomous LLM agents |
| 🟡 Instrumentation | Historical build duration reported as 0 s in baseline table and 1 s in analyzer output; test duration 2 s; one sanity test; release_simulated=1; policy_warnings=0 | [Design document, sections 6 and 8](https://github.com/anne500/home-assistant-bri-demo/blob/3ba7a1742ae322d4241777fafb1d9860519c01a0/docs/home-assistant-bri-demo.md) | Retain both build values rather than silently reconcile; raw historical CI run not retrieved; timings are not a benchmark |
| 🟢 Recommendations | Deterministic placeholder analyzer recommends more scenario tests | [Analyzer](https://github.com/anne500/home-assistant-bri-demo/blob/3ba7a1742ae322d4241777fafb1d9860519c01a0/agents/analyze_bri_run.py) | No live LLM invocation in this analyzer |
| 🟢 Configuration integration | Home Assistant #2: five implemented tests (directory, configuration file, YAML presence, parsing, no tabs) plus YAML linting | [Tests](https://github.com/anne500/home-assistant-bri-config-demo/blob/2cc893f0ca2c9348fb869bb4d07cecb9eccaca0f/tests/test_yaml_config.py), [CI](https://github.com/anne500/home-assistant-bri-config-demo/blob/2cc893f0ca2c9348fb869bb4d07cecb9eccaca0f/.github/workflows/demo2-ci.yml) | Historical passing execution previously reported; fresh run not retrieved; syntax/structure only, not Home Assistant runtime validation |
| 🟢 Policy conformance | ReleaseTruth: 30 synthetic scenarios × four scopes = 120/120 offline matches to draft policy-derived labels; 82/82 engineering tests at bf97553 | [Bounded pilot](https://github.com/anne500/release-truth/blob/d826841d111afe5cc04316b64a85c8d9544ef30d/docs/verification/BOUNDED_PILOT_SUBMISSION_20261210.md), [Citation boundary](https://github.com/anne500/release-truth/blob/d826841d111afe5cc04316b64a85c8d9544ef30d/docs/verification/CITATION_BOUNDARY_V1.md) | Offline conformance is not independent model accuracy |
| 🟢 Source ablation | RT-001: full, Linear-only, GitHub-only and empty evidence; baseline distinguishes contradiction, blocker and missing coverage | [Archived pilot and decision comparison](BOUNDED_PILOT_SUBMISSION_20261210.md) | One scenario across four correlated scopes |
| 🟡 LLM decision quality | Original 12 calls across six conditions: raw exact risk/recommendation/rule match 2/6; raw recommendation match 4/6; guarded exact match 6/6 by construction | [Pilot report and saved attempts](BOUNDED_PILOT_SUBMISSION_20261210.md) | No observed false-ready reduction; no generalized accuracy or safety claim |
| 🟢 Structural citation control | Original 10/12 invalid-citation responses; offline replay withheld 10/10 such outputs with no inference; two empty-citation passes | [Replay and original artifacts](CITATION_BOUNDARY_V1.md) | Citation presence and validity do not certify factual support; empty evidence remains a semantic risk |
| 🟢 Targeted citation prompt comparison | Same RT-001 full-evidence condition: original 0/2 structural passes; amended prompt 2/2 passes | [New run provenance](CITATION_BOUNDARY_V1.md) | Two calls per checkpoint, not a controlled causal or population estimate |
| 🟡 Semantic grounding | Both new explanations misinterpret matching completed Linear evidence; published baseline remains CRITICAL / NO-GO / R05 | [Citation boundary findings](CITATION_BOUNDARY_V1.md) | No semantic enforcement; assistant inspection, independent human assessment pending |
| 🟡 Human assessment | Researcher rated 12 archived responses: 96/116 applicable points (82.8%); two N/A ratings excluded | [Aggregate researcher review](CITATION_BOUNDARY_V1.md) | Non-blinded, unadjudicated researcher score; individual ratings private; second reviewer and independently validated labels pending |
| 🟢 Audit provenance | Five new replay/live files exactly match uploaded original bytes; original pilot retained separately | [Exact-byte evidence hashes](CITATION_BOUNDARY_V1.md), [PR #10](https://github.com/anne500/release-truth/pull/10) | Artifact consistency, not attestation of a live production system |
| ⚪ Productivity and generalization | No controlled shared-workload experiment | Future design: comparable tasks, independent labels, repeated runs and baseline comparison | No measured productivity gain, production safety benefit or cross-domain generalization claimed |

## 🔬 Interpretation and limitations

- Home Assistant #1 provides a GenAI-ready engineering automation reference. Its only checked-in sanity test is trivial. Packaging is simulated; the warning metric is hard-coded, and the packaging command permits failure. A green historical run is not a production release guarantee.
- Home Assistant #2 provides configuration syntax and structure checks. Five tests are present; historical CI success was previously reported, but current run history was not available in this inspection.
- ReleaseTruth investigates interpretation of release evidence and safeguards. It uses a synthetic corpus and a fixed policy. The guarded baseline is retained by design, not learned or independently validated.
- The December 10 original experiment (12 calls) and December 11 citation experiment (2 calls) are distinct checkpoints. Total 14 live calls; the replay adds zero. Do not pool the results as one accuracy experiment.
- REVIEW and NO-GO both hold the release under research-v3, but distinguish insufficient evidence from positive blocking evidence.
- The examples motivate separate evaluation of schema validity, citation validity and semantic grounding. They do not prove that GenAI improves release safety, productivity or generalization.
- No new Home Assistant execution or ReleaseTruth inference was required to prepare this consolidation.

## 🎓 Final Project Update wording

The Home Assistant demonstrations establish a GenAI-ready Build, Release and Integration (BRI) automation foundation through CI jobs, structured metrics, simulated packaging, and YAML configuration checks. ReleaseTruth complements that foundation by evaluating release-evidence reconciliation and AI decision quality. Its offline evaluator matched draft policy-derived labels for 120 conditions, and all 82 engineering tests passed. The original 12-call Qwen pilot achieved exact raw-model agreement with the policy baseline in two of six conditions, compared with six of six guarded decisions by construction. Ten original responses contained invalid citation identifiers. A separate publication boundary withheld all ten in offline replay; a targeted amended-prompt experiment yielded two structurally valid citations responses out of two, compared with zero out of two under the original prompt for the same condition. Both new explanations still contained a semantic interpretation error. A non-blinded researcher review of twelve original responses yielded 96/116 applicable points; independent review remains pending. These complementary demonstrations support the design of evidence-aware, policy-governed GenAI-assisted BRI systems, while leaving measured productivity, independent decision accuracy, and production-level safety to future evaluation.

## 🖥️ Presentation-ready content (not a generated slide deck)

### Slide A | From pipeline automation to release decision quality

- Home Assistant #1: five BRI stages plus deterministic metrics analysis.
- Home Assistant #2: YAML linting and five configuration tests.
- ReleaseTruth: evidence reconciliation, source ablation, model evaluation, policy authority.
- Complementary demonstrations; no claim of end-to-end integration.

**Private speaking notes:** Define BRI (Build, Release and Integration), CI (Continuous Integration), YAML (YAML Ain't Markup Language), and LLM (Large Language Model). Explain the difference between job-based automation, configuration checks, and actual LLM inference. Home Assistant #1 has only a trivial test and simulated packaging. Demo #2 checks syntax and structure, not runtime behavior.

### Slide B | Valid citations are not valid reasoning

- 82 engineering tests passed; 120 offline draft-label matches.
- 12-call pilot: raw exact decision match 2/6; guarded match 6/6 by construction.
- Offline replay: 10/10 invalid-citation explanations withheld.
- Targeted live citation passes: 0/2 → 2/2; semantic error persisted.
- Researcher review complete; independent review pending.

**Private speaking notes:** The original and amended prompts are separate checkpoints. The 120 conditions are not independent human-validated cases. Describe RT-001: Linear Done and GitHub Open release blocker for the same item. The model misinterprets the match even when its identifiers are valid. The deterministic policy returns CRITICAL / NO-GO. Both REVIEW and NO-GO prevent release. Do not equate structural checks or deterministic agreement with factual correctness. No broad safety or productivity claim.

## ✅ Submission boundary

This cross-case evidence consolidation is complete for the agreed December 11 submission scope. Independent ReleaseTruth review, Project 5 review/comparison, broader repeated evaluation, runtime retrieval, immutable runtime audit, product UI/remediation, and deployment are separate tasks. The Final Update and Google Slides have not been edited by this document.

## 🔄 December 11 fresh Home Assistant verification addendum

Both Home Assistant READMEs were updated without changing implementation or test code. This triggered new push CI runs. The earlier source checkpoints and historical observations above remain unchanged.

| Demo | Documentation-only commit | Fresh CI | Observation |
|---|---|---|---|
| #1 | [39b51f5](https://github.com/anne500/home-assistant-bri-demo/commit/39b51f5aa48fc738871998ab30b5b100d73ace74) | [48837069241](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241) | 🟢 All six CI jobs passed; build_seconds=0; test_seconds=2; 1 pytest test passed in 0.11 s; release_simulated=1; policy_warnings=0 (hard-coded); deterministic analysis succeeded |
| #2 | [7b1235f](https://github.com/anne500/home-assistant-bri-config-demo/commit/7b1235f12e686c576a702407ebb82ef09ba594c3) | [48837079373](https://github.com/anne500/home-assistant-bri-config-demo/actions/runs/48837079373) | 🟢 YAML lint passed; pytest 5 passed in 0.04 s |

Demo #2 direct job log evidence: [lint-and-test](https://github.com/anne500/home-assistant-bri-config-demo/actions/runs/48837079373/job/150166633688). Log timestamp 2026-12-11T17:31:01.9726365Z: `5 passed in 0.04s`. Both lint and test steps concluded success. This is a fresh configuration baseline execution, not full Home Assistant runtime validation.


### 🎨 Final visual and verification documentation

| Demo | Final documentation checkpoint | Evidence |
|---|---|---|
| Home Assistant #1 | [2a991ac](https://github.com/anne500/home-assistant-bri-demo/tree/2a991ac6bb06ce5531578c2f5808728ea0f5be8f) | [Verification record](https://github.com/anne500/home-assistant-bri-demo/blob/2a991ac6bb06ce5531578c2f5808728ea0f5be8f/docs/VERIFICATION_20261211.md) |
| Home Assistant #2 | [ee4d813](https://github.com/anne500/home-assistant-bri-config-demo/tree/ee4d813441753a3f100f0f7922e07840844fc99a) | [Verification record](https://github.com/anne500/home-assistant-bri-config-demo/blob/ee4d813441753a3f100f0f7922e07840844fc99a/docs/VERIFICATION_20261211.md) |

Demo #1's [fresh test job](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241/job/150167552676) and [analysis job](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48837069241/job/150168605390) confirm the observed metrics. Five workflow artifacts and their GitHub-reported digests are recorded in the Demo #1 verification record. Original artifact ZIPs were not independently downloaded or hash-checked. Demo #2's direct CI log confirms five passing tests and successful linting. The earlier unavailable-run-history caveat applies to historical runs only, not these fresh runs.

Both repositories now use the shared role-based visual palette, overview illustrations, architecture diagrams, roadmap and measured-result charts. These documentation-only commits preserve the implemented baseline. No additional GenAI inference or Home Assistant runtime validation was performed.

## 🔐 December 11 advisory-driven security verification addendum

The [official Home Assistant advisory](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) changes the release-readiness assessment without invalidating historical functional evidence.

| Case | Before | Remediation / after | Evidence status |
|---|---|---|---|
| Demo #1 | [2a991ac](https://github.com/anne500/home-assistant-bri-demo/tree/2a991ac6bb06ce5531578c2f5808728ea0f5be8f), [6/6 green run](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48838510930), [test log](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48838510930/job/150172913331): HA 2026.2.3, orjson 3.11.5, Python 3.13; one sanity test | [852dcc7](https://github.com/anne500/home-assistant-bri-demo/commit/852dcc7655e01c2ddbf04b7048eba9c6a385b864): HA 2026.12.2, Python 3.14, patched meteorjson + compatibility shim; fail-closed dependency and import checks; inventory artifacts | 🟡 Remediation committed; [CI run 48843327829](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829) pending at inspection. Do not claim patched runtime verified until CI and evidence pass. |
| Demo #2 | [ee4d813](https://github.com/anne500/home-assistant-bri-config-demo/tree/ee4d813441753a3f100f0f7922e07840844fc99a); active YAML workflow did not directly install HA or orjson; unused inherited workflow targeted master | [47b867e](https://github.com/anne500/home-assistant-bri-config-demo/commit/47b867e04e7c9a4bdcab4530f8ff2bdabeeeb271): remove inherited workflow on imports, keep active tests | 🟢 [CI job 150189045251](https://github.com/anne500/home-assistant-bri-config-demo/actions/runs/48843369783/job/150189045251): lint passed; five tests passed in 0.04 s. Installation log lists pytest 9.2.0, PyYAML 6.0.4, yamllint 1.38.0; no HA/orjson installed. Configuration-only scope. |

Security-specific records: [Demo #1](https://github.com/anne500/home-assistant-bri-demo/blob/master/docs/SECURITY_VERIFICATION_20261211.md) · [Demo #2](https://github.com/anne500/home-assistant-bri-config-demo/blob/imports/docs/SECURITY_VERIFICATION_20261211.md).

Research interpretation: a green functional pipeline is insufficient evidence for security-aware release readiness after a new advisory. Dependency inventory, version and import-path checks, evidence provenance and deterministic release gates are complementary controls. The advisory is a real external event; no live GenAI inference, exploit reproduction, comprehensive vulnerability assessment or production deployment was performed in this follow-up. No measured GenAI security benefit is claimed.

### 🟢 Subsequent Demo #1 build-stage verification

[Build job 150188980496](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829/job/150188980496) at 852dcc7 passed, including pip check (no broken requirements), Python 3.14.10, HA 2026.12.2, meteorjson 3.13.0, meteorjson-orjson 0.1.0, upstream-compatible orjson 3.13.0, and three targeted checks passing in 0.01 s. Build artifact 16554193881 was listed by GitHub (reported digest sha256:d53d07e207aac17264ed053d701b54fb2d4fa2a1858fc7071432a149cd4cfa4d, not independently rehashed). Integration passed; full test and downstream CI completion remained pending at inspection. This verifies the reviewed dependency/import control in the build environment, not complete runtime or production safety.


### 🟢 Final advisory remediation verification

| Case | Final verified implementation results | Documentation checkpoint |
|---|---|---|
| Demo #1 | [Run 48843327829](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829) at 852dcc7: 6/6 BRI jobs passed; [test job](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829/job/150189647305) confirmed 3/3 targeted checks (0.01 s), 4/4 total tests (0.02 s), pip check passed, Python 3.14.10, HA 2026.12.2, meteorjson 3.13.0, meteorjson-orjson 0.1.0, compatibility orjson 3.13.0 with function identity checks. JUnit-derived tests_total=4. | [17482b8](https://github.com/anne500/home-assistant-bri-demo/tree/17482b8bbf9483dd9fa2fa66c2e634413739d958), [security record](https://github.com/anne500/home-assistant-bri-demo/blob/17482b8bbf9483dd9fa2fa66c2e634413739d958/docs/SECURITY_VERIFICATION_20261211.md), [visual](https://github.com/anne500/home-assistant-bri-demo/blob/17482b8bbf9483dd9fa2fa66c2e634413739d958/assets/security-verification-20261211.svg) |
| Demo #2 | [Run 48843369783](https://github.com/anne500/home-assistant-bri-config-demo/actions/runs/48843369783) at 47b867e: YAML lint and 5/5 tests passed (0.04 s); unused inherited workflow removed, no HA/orjson installed by active workflow. | [c8210d8](https://github.com/anne500/home-assistant-bri-config-demo/tree/c8210d88636ad57b2604afb3b1dff5be3c717ccb), [security record](https://github.com/anne500/home-assistant-bri-config-demo/blob/c8210d88636ad57b2604afb3b1dff5be3c717ccb/docs/SECURITY_VERIFICATION_20261211.md), [visual](https://github.com/anne500/home-assistant-bri-config-demo/blob/c8210d88636ad57b2604afb3b1dff5be3c717ccb/assets/security-verification-20261211.svg) |

Final evidence supersedes the earlier pending CI observations, which are retained chronologically. Five Demo #1 CI artifacts and GitHub-reported digests are documented in its security record; original ZIP bytes were not independently rehashed. The documentation commits intentionally skip redundant CI; implementation runs above provide the verification evidence. The advisory-specific controls passed, not a comprehensive vulnerability assessment or production runtime certification. No new live LLM inference was performed.


## 🔗 Bounded actual-pipeline evidence interface (December 11, 2026)

[Interface report](HOME_ASSISTANT_EVIDENCE_INTERFACE_V1.md) · [Actual snapshot](evidence/home-assistant-actions-20261211/snapshot.json) · [Implementation a3b0f3f](https://github.com/anne500/release-truth/commit/a3b0f3fc32c9ee7a5dbc74bd48855c826df9a2f2) · [CI run 48853599958](https://github.com/anne500/release-truth/actions/runs/48853599958).

Read-only GitHub capture of Demo #1 run 48843327829 and Demo #2 run 48843369783 preserves the tested commit, attempt, UTC run/job timestamps, job and test outcomes, and five/zero artifact records respectively. The offline adapter constructs an existing ResearchBundle without inventing delivery approval. Both actual successful CI snapshots produce MEDIUM / REVIEW / R08_COVERAGE at the fixed replay clock; six deliberately inconsistent evidence mutations are rejected; stale-clock replay returns REVIEW / R07_FRESHNESS. Nine added checks passed as part of 91/91 engineering tests (0.53 s). The original 82-test checkpoint remains unchanged; no new LLM calls or frozen evaluation changes were made. One-time export and offline consumption are verified; continuous export, independently rehashed artifacts and live Linear integration are outside the scope. This supersedes earlier statements that the interface was entirely proposed, but not the limitations on runtime integration or production release readiness.
