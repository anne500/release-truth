# InsForge Control and Audit Plane

## Purpose

InsForge provides the live governance and audit layer for ReleaseTruth. It stores the agent's intent profile, source requirements, decision contract, policy rules, and analysis history independently from the Python implementation.

## Live intent profile

The production project contains an active profile with:

- ID: `release-truth-v1`
- Name: `ReleaseTruth Production Readiness`
- Required sources: `Linear`, `GitHub`
- Status: `active`
- Version: `1`

The profile requires cross-source evidence and prevents a one-source GO decision when an open release blocker contradicts a Done delivery claim.

![InsForge live intent profile](screenshots/10-insforge-live-intent-profile.png)

## Policy rules

The live profile enforces:

```json
{
  "minimum_source_count": 2,
  "require_cross_source_evidence": true,
  "require_source_provenance": true,
  "prohibit_single_source_go_decision": true,
  "open_release_blocker_overrides_done_claim": true,
  "require_kill_shot_comparison": true
}
```

The allowed risk values are:

```text
LOW, MEDIUM, HIGH, CRITICAL
```

The allowed recommendations are:

```text
GO, REVIEW, NO-GO
```

## Live audit run

The `analysis_runs` table stores the demonstrated `REL-6` decision:

- Execution mode: `live_hydradb_with_release_truth_decision`
- Release risk: `CRITICAL`
- Recommendation: `NO-GO`
- HydraDB: `verified_live`
- RocketRide: `verified_live_webhook`
- Pipeshift: `serverless_api_active_pending_wallet_credit`
- InsForge: `verified_live`

The audit record preserves the Linear delivery claim, the GitHub blocker evidence, the contradiction statement, integration state, and timestamp.

![InsForge live audit run](screenshots/11-insforge-live-audit-run.png)

### Historical integration-status note

The Pipeshift and RocketRide fields above reflect the state of the original hackathon run at the time that audit record was created. They are preserved as historical evidence and should not be interpreted as current architectural dependencies.

The thesis implementation now treats inference through a provider-independent adapter with local Ollama + `qwen3.5:4b` as the primary reproducible baseline. RocketRide and Pipeshift remain optional experimental providers/orchestrators.

## Why InsForge is still valuable for the thesis

InsForge is not used as a static configuration file. The policy and audit data are stored in a live production project. This allows ReleaseTruth to:

1. Change source requirements or release rules without rewriting the agent.
2. Version governance policy over time.
3. Preserve a record of what evidence and policy produced each verdict.
4. Compare decisions across model providers while holding policy constant.
5. Run policy-sensitivity experiments by changing thresholds or evidence requirements.
6. Support future approval, override, and remediation workflows.

## Thesis-oriented audit fields

Future analysis runs should additionally record:

```text
provider
model
model_version
decision_mode
deterministic_baseline_risk
deterministic_baseline_recommendation
model_agrees_with_baseline
source_scope
latency_ms
input_tokens
output_tokens
estimated_cost
policy_version
```

These fields make provider-to-provider and policy-sensitivity experiments easier to analyze quantitatively.

## Evidence files

```text
docs/screenshots/10-insforge-live-intent-profile.png
docs/screenshots/11-insforge-live-audit-run.png
```
