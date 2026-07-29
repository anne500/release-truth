# ReleaseTruth — 3-Minute Pitch Script

## 0:00–0:25 — Problem

Release teams make high-stakes decisions from fragmented tools. A work item may be marked Done in Linear while GitHub still contains an open release blocker. Looking at either system alone produces an incomplete—and potentially dangerous—answer.

ReleaseTruth is a cross-source release-readiness agent that asks a simple question: **Does the implementation evidence agree with the delivery claim?**

## 0:25–0:55 — Demo scenario

In our demo, Linear issue `REL-6`, titled **ReleaseTruth production integrations**, is marked **Done** with **Urgent** priority and says the production demo is approved.

But GitHub contains an issue titled **ReleaseTruth production integrations incomplete**. It is still **Open**, marked as a **Release blocker**, and lists HydraDB, Pipeshift, InsForge, and the final production workflow as incomplete.

Those two records contradict each other.

## 0:55–1:35 — Architecture

HydraDB is the context layer. We connected GitHub and Linear into the same shared collection, `default-tenant / release-truth-demo`. This allows one query to retrieve both the delivery claim and the implementation evidence.

The ReleaseTruth decision layer compares the records and returns a structured verdict. Pipeshift is the inference adapter designed to host that decision model. RocketRide Cloud provides the webhook-triggered workflow entry point. InsForge defines the agent's intent, evidence policy, and output contract.

The architecture is:

**Linear and GitHub → HydraDB → ReleaseTruth decision layer → CRITICAL risk / NO-GO**, exposed through RocketRide and governed by the InsForge profile.

## 1:35–2:10 — Live proof

First, I run the HydraDB query in the shared collection. The result shows the GitHub issue as Open and a release blocker, while the Linear record says the release is Done.

Then I run the local prototype. It reads the captured HydraDB evidence and returns:

**Release risk: CRITICAL. Recommendation: NO-GO.**

The RocketRide webhook has also been deployed and tested from PowerShell, proving the managed workflow entry point.

## 2:10–2:40 — Kill shot

The kill shot is source removal.

If I scope the query to Linear only, the release appears complete. If I scope it to GitHub only, I see the blocker but cannot prove it contradicts an approved delivery claim. Only the combined context produces the justified NO-GO decision.

That means ReleaseTruth is not a wrapper around one API. Its value depends on cross-source evidence.

## 2:40–3:00 — Impact

ReleaseTruth can prevent false release approvals caused by stale tickets, disconnected systems, or optimistic reporting. The same design can extend to Slack commitments, CI failures, security findings, incidents, and deployment telemetry.

The principle is simple:

**Do not trust a release status until the evidence agrees across systems.**
