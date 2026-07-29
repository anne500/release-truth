# ReleaseTruth

ReleaseTruth is a release-readiness agent for the Agents You Love 2 hackathon. It answers questions that cannot be answered by a single tool, such as:

> Which release items marked Done in Linear are contradicted by open GitHub issues showing incomplete implementation?

The demo proves a production release contradiction:

- Linear issue `REL-6` says **ReleaseTruth production integrations** are **Done** and **Urgent**.
- GitHub issue **ReleaseTruth production integrations incomplete** remains **Open**, marks the item as a **Release blocker**, and lists incomplete work.
- HydraDB retrieves both sources from the shared collection `default-tenant / release-truth-demo`.
- The decision layer returns **CRITICAL risk — NO-GO**.

## Hackathon requirement mapping

| Requirement | ReleaseTruth implementation |
|---|---|
| Two or more connectors | HydraDB connects GitHub + Linear into the same collection. |
| Kill shot | Re-run the query scoped to only Linear or only GitHub; the contradiction disappears. |
| Runs live | HydraDB dashboard + RocketRide webhook pipeline + local/API agent. |
| 90 seconds | Query, show result, scope to one source, show degradation. |
| Pipeshift | Decision model endpoint converts HydraDB evidence into a release risk verdict. |
| RocketRide Cloud | Webhook pipeline receives a release check request and returns the verdict. |
| InsForge | Intent profile defines the ReleaseTruth agent's enterprise behavior and deployment lifecycle. |

## Quick start: local demo

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python src/release_truth_agent.py --offline evidence/sample_hydradb_results.json
```

Expected result:

```text
Release risk: CRITICAL
Recommendation: NO-GO
```

## Live configuration

Create a `.env` file from `.env.example` and set:

- `HYDRADB_API_KEY`
- `HYDRADB_TENANT_ID=default-tenant`
- `HYDRADB_COLLECTION=release-truth-demo`
- `PIPESHIFT_ENDPOINT_URL`
- `PIPESHIFT_API_KEY`
- `ROCKETRIDE_WEBHOOK_URL`
- `ROCKETRIDE_PUBLIC_AUTH_KEY`

Then run:

```bash
python src/release_truth_agent.py --live
```

## Architecture

1. Linear supplies the delivery claim.
2. GitHub supplies implementation evidence.
3. HydraDB retrieves both sources from one context graph.
4. Pipeshift provides the inference layer for the structured risk verdict.
5. RocketRide exposes the workflow through a webhook-triggered pipeline.
6. InsForge defines the agent intent, policy, evidence requirements, and output contract.

## Submission files

- `src/release_truth_agent.py` — working local/live agent
- `evidence/sample_hydradb_results.json` — captured cross-source evidence
- `insforge/intent_profile.yaml` — enterprise intent and policy profile
- `rocketride/request.json` — webhook request payload
- `docs/PROJECT_DESCRIPTION.md` — detailed project write-up
- `docs/PITCH_SCRIPT_3_MIN.md` — three-minute presentation script
- `docs/SUBMISSION_CHECKLIST.md` — final submission checklist
