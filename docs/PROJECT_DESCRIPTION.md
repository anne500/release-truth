# ReleaseTruth — Project Description

## One-line pitch

ReleaseTruth is a cross-source release-readiness agent that detects when delivery tracking says a release is complete while implementation evidence still shows open blockers.

## The problem

Release decisions are rarely contained in one system. Product and program teams may mark work **Done** in Linear, while engineers still have open GitHub issues, incomplete integrations, or unresolved blockers. Looking at only one tool can create a false sense of readiness.

ReleaseTruth answers a question that cannot be answered from a single source:

> Which release items marked Done in Linear are contradicted by open GitHub evidence showing incomplete implementation?

## Working demonstration

The prototype uses a deliberately contradictory release scenario:

- **Linear `REL-6`** — `ReleaseTruth production integrations`
  - Status: **Done**
  - Priority: **Urgent**
  - Claim: the production demo is approved.
- **GitHub issue** — `ReleaseTruth production integrations incomplete`
  - Status: **Open**
  - Priority: **Release blocker**
  - Evidence: only RocketRide is complete; HydraDB, Pipeshift, InsForge, and the final production workflow remain incomplete.

HydraDB retrieves both records from the shared collection:

```text
default-tenant / release-truth-demo
```

The local decision engine then returns:

```text
Release risk: CRITICAL
Recommendation: NO-GO
```

## How the four technologies are woven together

### HydraDB — cross-source evidence layer

HydraDB is the core retrieval and grounding layer. GitHub and Linear are connected to the same HydraDB database and collection so the agent can retrieve delivery claims and implementation evidence together.

This is load-bearing: when the query is scoped to only Linear, the agent sees the `Done` claim but misses the blocker. When scoped to only GitHub, it sees the blocker but cannot prove that it contradicts a delivery commitment. Only cross-source retrieval exposes the release risk.

### Pipeshift — model inference adapter

The Python agent includes a Pipeshift adapter that sends the HydraDB evidence bundle to a hosted model endpoint and expects a structured release verdict containing:

- the Linear issue;
- the GitHub issue;
- the contradiction;
- release risk;
- GO/NO-GO recommendation;
- justification.

For the submitted prototype, the working local demo falls back to a deterministic decision function when a Pipeshift endpoint is not configured. The Pipeshift integration contract is implemented in `src/release_truth_agent.py`, but a live Pipeshift model deployment was not completed before the hackathon deadline.

### RocketRide Cloud — webhook workflow layer

RocketRide Cloud provides the managed workflow entry point. A webhook pipeline named `release-truth-hello-world` was created, deployed, and tested from PowerShell. The repository includes the release-check request payload in `rocketride/request.json`.

The intended production flow is:

```text
Webhook request → ReleaseTruth agent → HydraDB evidence → Pipeshift verdict → Return Text
```

The submitted demo proves the RocketRide webhook path independently and the local ReleaseTruth decision path independently.

### InsForge — intent and policy profile

The InsForge contribution is represented by `insforge/intent_profile.yaml`. It defines the enterprise behavior of the agent:

- require GitHub and Linear evidence;
- require citations;
- prohibit unsupported one-source decisions;
- require the kill-shot comparison;
- return a fixed output contract;
- restrict risk levels to LOW, MEDIUM, HIGH, or CRITICAL.

This profile is included as a configuration artifact. It was not connected to a live InsForge runtime before the deadline.

## Architecture

```text
Linear ─┐
        ├─> HydraDB shared collection ─> ReleaseTruth decision layer ─> CRITICAL / NO-GO
GitHub ─┘                                  │
                                          ├─> Pipeshift endpoint adapter
                                          ├─> RocketRide webhook workflow
                                          └─> InsForge intent/policy profile
```

## Kill shot

The most important demonstration is the retrieval degradation test:

1. Query the shared HydraDB collection and retrieve both Linear and GitHub evidence.
2. Scope retrieval to Linear only: the release appears complete.
3. Scope retrieval to GitHub only: the blocker appears, but the contradictory commitment disappears.
4. Restore both sources: the agent can justify a CRITICAL / NO-GO decision.

This proves that the agent is not a wrapper around one API. The value comes from joining evidence that no single source can provide.

## Current prototype status

### Working

- Public GitHub repository
- Local ReleaseTruth decision agent
- HydraDB GitHub connector
- HydraDB Linear connector
- Shared cross-source collection
- Contradiction retrieval query
- RocketRide webhook pipeline
- PowerShell webhook test
- Deterministic CRITICAL / NO-GO output

### Partial or planned

- Live Pipeshift-hosted model endpoint
- Live InsForge runtime deployment
- Final RocketRide pipeline that calls HydraDB and Pipeshift end to end

## Impact

ReleaseTruth helps release managers, engineering leaders, and DevOps teams avoid approving deployments from stale or inconsistent status reports. The same pattern can extend to Slack promises, CI results, security findings, incident systems, email approvals, and deployment telemetry.

The core idea is simple:

> Do not trust a release status until the evidence agrees across systems.
