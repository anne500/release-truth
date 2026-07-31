# ReleaseTruth

## AI release-readiness verification with cross-source evidence

**Tagline:** Truth before release.

ReleaseTruth is an AI release-readiness agent that verifies whether a product is genuinely ready for production by comparing delivery claims with current engineering evidence. Instead of trusting a single status field, it connects planning and implementation systems, retrieves the evidence behind a release, detects contradictions, and returns an auditable **GO**, **REVIEW**, or **NO-GO** recommendation.

The project was created for the **Agents You Love 2** hackathon and is designed around four load-bearing platform integrations:

- **HydraDB** for cross-source context and evidence retrieval.
- **Pipeshift** for specialized inference and evidence-grounded explanation.
- **RocketRide Cloud** for managed workflow orchestration.
- **InsForge** for intent, policy, lifecycle, and audit management.

---

## 1. The problem

Modern release decisions are made across fragmented systems.

A roadmap item may be marked **Done** in a planning tool while the corresponding implementation issue remains open in GitHub. CI may be failing even though a release checklist is complete. A deployment may be approved while a recent incident or unresolved blocker says otherwise.

Each individual source can appear internally consistent, but the release decision is still wrong because the truth is distributed.

This creates a high-risk failure mode:

> A team can make a confident release decision from incomplete evidence.

Traditional dashboards summarize one system at a time. Generic chatbots can restate retrieved records, but they do not reliably prove whether a release claim is contradicted by implementation evidence. ReleaseTruth is built specifically to answer that cross-system question.

---

## 2. The impossible question

The central ReleaseTruth question is:

> **Which release items marked Done in Linear are contradicted by open GitHub issues showing incomplete implementation?**

This question cannot be answered correctly from either source alone.

- **Linear alone** shows the official delivery claim.
- **GitHub alone** shows current implementation evidence.
- **Only the combined evidence** reveals that the release claim and engineering reality conflict.

That dependency is the core of the product and the basis of the hackathon kill-shot demonstration.

---

## 3. The ReleaseTruth solution

ReleaseTruth performs six steps:

1. **Trigger** a release-readiness check through RocketRide Cloud or the local prototype.
2. **Load intent and policy** from the InsForge control plane.
3. **Retrieve evidence** from a shared HydraDB collection containing Linear and GitHub records.
4. **Analyze contradictions** using a specialized Pipeshift inference layer.
5. **Assign risk and recommendation** using a structured decision contract.
6. **Return an audit-ready result** with sources, evidence, rationale, and workflow metadata.

The output is intentionally operational rather than conversational:

```json
{
  "release_risk": "CRITICAL",
  "recommendation": "NO-GO",
  "contradiction": "Linear reports the release item as Done while GitHub shows an open release blocker with incomplete implementation evidence.",
  "sources_used": ["Linear", "GitHub"]
}
```

---

## 4. Demonstrated release scenario

The prototype uses a live contradiction across two connected systems.

### Linear delivery claim

- Issue: `REL-6`
- Title: `ReleaseTruth production integrations`
- Status: `Done`
- Priority: `Urgent`
- Delivery claim: approved for the production demo

### GitHub implementation evidence

- Issue: `ReleaseTruth production integrations incomplete`
- Status: `Open`
- Priority: `Release blocker`
- Completed item: RocketRide Cloud webhook deployed and tested
- Incomplete items: HydraDB cross-source query, Pipeshift inference endpoint, InsForge intent profile, and final production workflow

### ReleaseTruth verdict

- Risk: `CRITICAL`
- Recommendation: `NO-GO`
- Reason: the official delivery claim is contradicted by the current implementation state

This scenario is simple enough to understand in seconds, but representative of a real enterprise release-governance problem.

---

## 5. Architecture

![ReleaseTruth Architecture](./release-truth-architecture.svg)

### End-to-end production path

```text
RocketRide webhook
        |
        v
InsForge intent + policy
        |
        v
HydraDB cross-source retrieval
   Linear + GitHub evidence
        |
        v
Pipeshift release evidence judge
        |
        v
GO / REVIEW / NO-GO
        |
        v
RocketRide response + InsForge audit record
```

The system separates evidence retrieval, policy, inference, orchestration, and decision presentation so each component has a clear and necessary role.

---

## 6. How the four platforms are woven together

### 6.1 HydraDB — cross-source evidence layer

HydraDB is the foundation of the answer.

ReleaseTruth connects **Linear** and **GitHub** to a shared collection:

```text
default-tenant / release-truth-demo
```

The query console uses graph-context retrieval to surface both the official delivery claim and the implementation blocker in one evidence trace. The result includes retrieved chunks, relationships, provenance, and relevance scores.

HydraDB is load-bearing because the contradiction does not exist in either source independently. It only becomes visible when both records are retrieved together.

### 6.2 Pipeshift — specialized release evidence judge

Pipeshift provides the reasoning layer that converts retrieved evidence into a structured release verdict.

The specialized prompt instructs the model to:

- distinguish delivery claims from implementation evidence;
- identify direct contradictions;
- list completed and incomplete integrations;
- assign a risk level;
- return one of `GO`, `REVIEW`, or `NO-GO`;
- cite the source systems used;
- avoid inventing facts not present in the retrieved evidence.

The intended output contract is strict JSON so the verdict can be consumed by RocketRide and stored by InsForge without brittle text parsing.

### 6.3 RocketRide Cloud — managed orchestration layer

RocketRide Cloud provides the managed workflow entry point.

A webhook request starts the release check, passes the release identifier and source scope into the workflow, invokes the required services, and returns the structured result. RocketRide also provides the trace that proves the analysis ran as a managed cloud pipeline rather than as a local-only script.

The workflow contract is designed around a request such as:

```json
{
  "release_id": "REL-6",
  "source_scope": ["Linear", "GitHub"],
  "question": "Is this release genuinely ready for production?"
}
```

### 6.4 InsForge — intent, policy, lifecycle, and audit layer

InsForge defines what the ReleaseTruth agent is allowed and required to prove.

The intent profile contains:

- the impossible question;
- required source systems;
- minimum source count;
- accepted risk levels;
- accepted recommendations;
- the rule for conflicting delivery and implementation evidence;
- the required output schema;
- audit and lifecycle metadata.

A representative policy is:

```yaml
name: release-readiness-verification
required_sources:
  - Linear
  - GitHub
minimum_source_count: 2
allowed_recommendations:
  - GO
  - REVIEW
  - NO-GO
conflict_rule: >-
  A release cannot receive GO when a Done delivery claim is contradicted
  by an open implementation blocker.
```

InsForge makes the agent governable: the release policy can evolve independently from the source connectors and inference implementation.

---

## 7. The kill shot

The demo proves that the answer depends on the combined graph.

### Full cross-source run

```text
Linear + GitHub
→ Done claim and open blocker retrieved together
→ contradiction detected
→ CRITICAL / NO-GO
```

### Single-source rerun

```text
Linear only
→ Done claim remains
→ implementation contradiction disappears
→ answer becomes misleading or insufficient
```

or:

```text
GitHub only
→ blocker remains
→ no authoritative delivery claim to contradict
→ the release-level conclusion is incomplete
```

The answer therefore degrades when either source is removed. This is not a hardcoded summary; it is a source-ablation demonstration of why cross-system retrieval is necessary.

---

## 8. Working prototype

The repository includes a reproducible local prototype that can run without external credentials:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python .\src\release_truth_agent.py --offline .\evidence\sample_hydradb_results.json
```

Expected result:

```text
Release risk: CRITICAL
Recommendation: NO-GO
```

The offline mode uses a captured evidence payload representing the live HydraDB result. It exists for reproducibility and judging reliability; the live HydraDB screenshots demonstrate the actual cross-source retrieval.

---

## 9. Decision policy

ReleaseTruth uses a conservative release-governance policy.

| Evidence state | Risk | Recommendation |
|---|---:|---|
| Delivery claim and implementation evidence agree; no blockers found | LOW | GO |
| Evidence is incomplete, stale, or ambiguous | MEDIUM | REVIEW |
| Significant unresolved implementation risk exists | HIGH | REVIEW or NO-GO |
| A Done/approved claim is directly contradicted by an open release blocker | CRITICAL | NO-GO |

The final recommendation is accompanied by the evidence and rationale so a release manager can understand and challenge the decision.

---

## 10. Auditability and safety

ReleaseTruth is designed for high-trust operational use.

Every decision should preserve:

- release identifier;
- workflow run identifier;
- policy version;
- timestamp;
- sources requested and sources retrieved;
- evidence excerpts and source links;
- retrieval scores;
- model/provider metadata;
- risk and recommendation;
- human approval or override, when applicable.

The system does not automatically modify external systems in the core demo. Future remediation actions are designed as explicit, human-approved operations.

No API key, private token, or secret is committed to the repository. Runtime credentials are supplied through environment variables or managed secrets.

---

## 11. Why this matters

ReleaseTruth changes release management from status aggregation to evidence verification.

### Operational impact

- Prevent false-ready releases.
- Reduce production incidents caused by incomplete implementation.
- Give release managers a single evidence-backed decision.
- Expose contradictions before a deployment begins.
- Reduce time spent manually reconciling planning and engineering tools.

### Organizational impact

- Improve trust between product, engineering, release, and operations teams.
- Create an auditable definition of done.
- Make release decisions repeatable rather than personality-driven.
- Provide a policy layer that can support regulated or safety-critical environments.

---

## 12. Differentiation

ReleaseTruth is not another generic project-status chatbot.

Its differentiators are:

1. **Cross-source contradiction detection** rather than single-source summarization.
2. **Operational decisions** rather than open-ended prose.
3. **Source ablation** that proves the answer depends on multiple systems.
4. **Explicit policy and intent management** rather than hidden prompt logic.
5. **Evidence-level auditability** suitable for enterprise release governance.

---

## 13. Current verification status

This section should be updated immediately before the repository is made public.

| Component | Verified state |
|---|---|
| Local ReleaseTruth agent | Runs successfully and returns `CRITICAL / NO-GO` from captured evidence |
| HydraDB | Linear and GitHub connected to one shared collection; cross-source contradiction retrieved live |
| RocketRide Cloud | Cloud webhook pipeline deployed and successfully invoked |
| Pipeshift | Specialized inference endpoint and final workflow wiring are being completed |
| InsForge | Intent profile and final runtime integration are being completed |
| Public repository | Kept private during development; will be made public for submission |

This status table is intentionally explicit so the final submission never claims functionality that has not been demonstrated.

---

## 14. Demo plan

### Ninety-second product demonstration

**0–15 seconds — Problem**  
Show the Linear issue marked `Done` and the GitHub issue marked `Open / Release blocker`.

**15–45 seconds — Cross-source answer**  
Run or display the HydraDB query against `release-truth-demo`. Show both records and explain that the combined evidence produces `CRITICAL / NO-GO`.

**45–70 seconds — Kill shot**  
Rerun with one source removed. Show that the contradiction disappears or the answer becomes insufficient.

**70–90 seconds — Architecture and impact**  
Explain that RocketRide orchestrates the request, InsForge governs intent and policy, HydraDB supplies cross-source truth, and Pipeshift produces the structured explanation.

---

## 15. Future roadmap

ReleaseTruth can grow into a release command center with:

- Jira, Slack, Jenkins, deployment, incident, and observability connectors;
- historical release-risk learning;
- CI/CD quality-gate enforcement;
- human-approved remediation actions;
- release history and policy editing in InsForge;
- confidence calibration and evaluation datasets;
- cost and usage metering;
- enterprise multi-team isolation and compliance controls.

The same architecture can be applied to aerospace, automotive, robotics, healthcare, finance, and other environments where a false-ready decision can be expensive or unsafe.

---

## 16. Submission summary

**Working prototype:** Local agent plus live HydraDB cross-source evidence and RocketRide webhook validation.  
**Source code:** This repository, made public at submission time.  
**Project description:** This document.  
**Pitch deck/video:** Architecture diagram and three-minute presentation materials in the `docs/` directory.

ReleaseTruth delivers a simple but consequential promise:

> **Do not release because one system says Done. Release when the evidence agrees.**
