# ReleaseTruth

> **Truth before release.**

ReleaseTruth is an AI release-readiness agent that detects when delivery tracking says a release is complete while current engineering evidence still shows open blockers.

It answers a question that cannot be answered from one system alone:

> **Which release items marked Done in Linear are contradicted by open GitHub issues showing incomplete implementation?**

The demonstrated scenario joins a Linear `Done` claim with an open GitHub release blocker and returns:

```text
Release risk: CRITICAL
Recommendation: NO-GO
```

## Architecture

![ReleaseTruth architecture](docs/release-truth-architecture.svg)

ReleaseTruth is designed around four load-bearing services:

- **HydraDB** — cross-source retrieval from Linear and GitHub.
- **Pipeshift** — specialized evidence analysis and structured explanation.
- **RocketRide Cloud** — managed webhook orchestration.
- **InsForge** — intent, policy, lifecycle, and audit management.

Read the full [project description](docs/PROJECT_DESCRIPTION.md).

## Working prototype

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r .\requirements.txt
python .\src\release_truth_agent.py --offline .\evidence\sample_hydradb_results.json
```

### Linux or macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/release_truth_agent.py --offline evidence/sample_hydradb_results.json
```

Expected result:

```json
{
  "release_risk": "CRITICAL",
  "recommendation": "NO-GO",
  "contradiction": "Linear claims the release item is Done, but GitHub shows an open release blocker with incomplete implementation evidence."
}
```

## Demonstrated cross-source evidence

### Linear

- Issue: `REL-6`
- Title: `ReleaseTruth production integrations`
- Status: `Done`
- Priority: `Urgent`

### GitHub

- Issue: `ReleaseTruth production integrations incomplete`
- Status: `Open`
- Priority: `Release blocker`

### HydraDB

Both sources are synchronized into:

```text
default-tenant / release-truth-demo
```

Graph-context retrieval surfaces the contradictory records in the same query result.

## Kill shot

```text
Linear + GitHub
→ contradiction found
→ CRITICAL / NO-GO

Linear only
→ Done claim remains
→ blocker disappears
→ answer degrades
```

This proves that the useful answer depends on multiple connected sources rather than a hardcoded response.

## Repository structure

```text
docs/
  PROJECT_DESCRIPTION.md
  release-truth-architecture.svg
  UPGRADE_ROADMAP.md
evidence/
  sample_hydradb_results.json
insforge/
  intent_profile.yaml
rocketride/
  request.json
src/
  release_truth_agent.py
requirements.txt
README.md
```

## Current verification status

| Component | Status |
|---|---|
| Local agent | Verified |
| HydraDB Linear + GitHub retrieval | Verified live |
| RocketRide webhook | Verified live |
| Pipeshift endpoint | Final wiring in progress |
| InsForge runtime | Final wiring in progress |
| Repository visibility | Private during development; public at submission |

The repository will only be made public after secrets, documentation, screenshots, and the final submission package have been reviewed.

## Submission materials

- [Detailed project description](docs/PROJECT_DESCRIPTION.md)
- [Architecture diagram](docs/release-truth-architecture.svg)
- [Upgrade roadmap](docs/UPGRADE_ROADMAP.md)
- Local working prototype
- Captured cross-source evidence
- RocketRide request payload
- InsForge intent profile

## Core principle

> **Do not release because one system says Done. Release when the evidence agrees.**
