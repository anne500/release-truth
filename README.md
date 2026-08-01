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

ReleaseTruth is built around four load-bearing services:

- **HydraDB** — cross-source retrieval from Linear and GitHub.
- **Pipeshift** — specialized evidence analysis and structured explanation.
- **RocketRide Cloud** — managed webhook orchestration.
- **InsForge** — live intent, policy, lifecycle, and audit management.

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

## HydraDB evidence and kill shot

Read the complete [HydraDB kill-shot walkthrough](docs/HYDRADB_KILL_SHOT.md).

### Full cross-source retrieval

![Full HydraDB cross-source result](docs/screenshots/06-hydradb-full-cross-source-result.png)

### GitHub-only ablation

The blocker remains, but the official Linear delivery commitment disappears.

![HydraDB GitHub-only kill shot](docs/screenshots/07-hydradb-kill-shot-github-only.png)

### Linear-only ablation

The `Done` claim remains, but the open GitHub blocker disappears, creating false-ready risk.

![HydraDB Linear-only kill shot](docs/screenshots/08-hydradb-kill-shot-linear-only.png)

| Retrieval scope | Evidence available | What disappears | Result |
|---|---|---|---|
| Linear + GitHub | Delivery claim and open implementation blocker | Nothing material | Contradiction is provable; `CRITICAL / NO-GO` |
| GitHub only | Open release blocker | Official Linear delivery commitment | Cannot prove the blocker contradicts an approved release |
| Linear only | `Done` and approved delivery claim | Current implementation blocker | Release can falsely appear ready |

## Live InsForge control plane

Read the [InsForge control and audit walkthrough](docs/INSFORGE_CONTROL_PLANE.md).

The production InsForge project now contains:

- active intent profile `release-truth-v1`;
- required sources `Linear` and `GitHub`;
- versioned cross-source release policy;
- a live `REL-6` audit record;
- recorded result `CRITICAL / NO-GO`;
- integration-state metadata for HydraDB, RocketRide, Pipeshift, and InsForge.

### Live intent profile

![InsForge live intent profile](docs/screenshots/10-insforge-live-intent-profile.png)

### Live audit run

![InsForge live audit run](docs/screenshots/11-insforge-live-audit-run.png)

This makes InsForge a live governance and audit layer rather than a static YAML artifact.

## Repository structure

```text
docs/
  HYDRADB_KILL_SHOT.md
  INSFORGE_CONTROL_PLANE.md
  PROJECT_DESCRIPTION.md
  release-truth-architecture.svg
  UPGRADE_ROADMAP.md
  screenshots/
    06-hydradb-full-cross-source-result.png
    07-hydradb-kill-shot-github-only.png
    08-hydradb-kill-shot-linear-only.png
    10-insforge-live-intent-profile.png
    11-insforge-live-audit-run.png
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
| HydraDB single-source kill shot | Verified live |
| RocketRide webhook | Verified live |
| InsForge intent profile | Verified live |
| InsForge audit run | Verified live |
| Pipeshift serverless API | Active; live inference waiting for hackathon wallet credits |
| Final RocketRide end-to-end workflow | Pending |
| Repository visibility | Private during development; public at submission |

## Submission materials

- [Detailed project description](docs/PROJECT_DESCRIPTION.md)
- [Architecture diagram](docs/release-truth-architecture.svg)
- [HydraDB evidence and kill shot](docs/HYDRADB_KILL_SHOT.md)
- [InsForge control and audit plane](docs/INSFORGE_CONTROL_PLANE.md)
- [Upgrade roadmap](docs/UPGRADE_ROADMAP.md)
- Local working prototype
- RocketRide request payload

## Core principle

> **Do not release because one system says Done. Release when the evidence agrees.**
