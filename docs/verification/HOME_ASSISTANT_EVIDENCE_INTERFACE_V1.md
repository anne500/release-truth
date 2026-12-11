# 🔗 Home Assistant → ReleaseTruth | Evidence interface v1

**Date:** December 11, 2026. **Scope:** one-time read-only capture of two actual successful first-attempt GitHub Actions runs and an offline adapter. No changes to either source repository, existing policy, CI definition, or frozen research dataset.

[Snapshot](evidence/home-assistant-actions-20261211/snapshot.json) · [Adapter](../../src/releasetruth/home_assistant_evidence.py) · [Tests](../../tests/test_home_assistant_evidence.py)

| Source | Tested commit | Run / attempt | Actual tests | Artifact metadata |
|---|---|---|---|---|
| Demo #1 | 852dcc7 | [48843327829](https://github.com/anne500/home-assistant-bri-demo/actions/runs/48843327829) / 1 | 4 passed, including 3 targeted checks | 5 |
| Demo #2 | 47b867e | [48843369783](https://github.com/anne500/home-assistant-bri-config-demo/actions/runs/48843369783) / 1 | 5 passed; YAML lint passed | 0 (none uploaded) |

## 🏗️ Interface

```mermaid
flowchart LR
 A["Actual HA CI runs"] --> B["Read-only API snapshot"]
 B --> C["Identity and metadata validator"]
 C --> D["Existing ResearchBundle"]
 D --> E["research-v3 policy"]
 E --> F["REVIEW: missing Linear delivery evidence"]
 classDef blue fill:#DBEAFE,stroke:#2563EB,color:#172554
 classDef teal fill:#CCFBF1,stroke:#0F766E,color:#134E4A
 classDef amber fill:#FEF3C7,stroke:#B45309,color:#78350F
 classDef purple fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95
 class A,C blue
 class B,D teal
 class E purple
 class F amber
```

The snapshot records repository, candidate ID (repository@tested commit), run ID/attempt/workflow, UTC run and job times, job outcomes, selected timestamped test log lines, and artifact IDs/digests/expiry/commit linkage. GitHub's releases endpoint returned no releases for either repository; no published release or real deployment is asserted. Upstream Home Assistant dependency version is not the demo release identity. The run attempt is restricted to 1 because artifact metadata does not expose attempt identity. CI success is retained as success; no synthetic Linear record or closed issue is created.

## 🧪 Verification

The capture was retrieved directly from GitHub using read-only APIs and checked for run, commit, attempt and test-summary consistency before commit. Offline adapter tests exercise two actual snapshots, six deliberate identity/evidence mutations, and a stale-clock replay. Run from the repository root:

```powershell
python -m pytest -q tests/test_home_assistant_evidence.py
```

The replay clock is fixed at 2026-12-11T18:07:17Z for the two actual snapshots; the separate stale test uses a clock more than 24 hours later. Expected results are REVIEW / R08_COVERAGE for each fresh GitHub-only candidate and REVIEW / R07_FRESHNESS for the stale case. These expectations are not observed test results until the test run completes.

## ⚠️ Boundaries

This is an offline evidence handoff, not an automated recurring exporter or integrated live deployment. Snapshot fields are selected API metadata and decoded log excerpts, not signed attestations or full raw logs. Artifact digests are GitHub-reported; ZIP contents have not been downloaded or rehashed. No JUnit XML independently parsed. No claim of general parser coverage, failed-run ingestion, full runtime security or GenAI decision accuracy. No new model calls. The snapshot is intentionally separate from the frozen synthetic evaluation dataset. Existing 24-hour policy is unchanged; replay clock is not evidence of current readiness.

## 🟢 Observed CI acceptance and report handoff

[Implementation commit a3b0f3f](https://github.com/anne500/release-truth/commit/a3b0f3fc32c9ee7a5dbc74bd48855c826df9a2f2) · [CI run 48853599958](https://github.com/anne500/release-truth/actions/runs/48853599958) · [Job log](https://github.com/anne500/release-truth/actions/runs/48853599958/job/150225306839).

- 91 engineering tests passed in 0.53 s, including the nine added interface checks: two real snapshots, six deliberate evidence mutations, one stale-clock replay.
- Both real first-attempt snapshots produce MEDIUM / REVIEW / R08_COVERAGE at the declared fixed clock; stale replay produces MEDIUM / REVIEW / R07_FRESHNESS. The six mutations are rejected. These are deterministic regression checks, not independent labels or new CI executions for Home Assistant.
- Existing deterministic CLI smoke test, research-policy conformance step, and no-model-call pilot planning step all passed. No policy, frozen evaluation fixture, Home Assistant repository or existing workflow was changed.
- ReleaseTruth now consumes a bounded real engineering-evidence snapshot offline. Collection was performed once through read-only GitHub APIs; automated recurring export, independent artifact byte verification, live cross-source integration, and production release authorization are not demonstrated.

**Report wording:** A versioned interface captured two actual Home Assistant GitHub Actions runs and translated their evidence into the unchanged ReleaseTruth research bundle. The adapter validated repository-scoped candidate, commit, run attempt, job and timestamp consistency, test-log summaries and artifact metadata. Nine interface checks passed within a 91-test regression suite. Both real successful CI snapshots yielded REVIEW because Linear delivery evidence was absent; stale evidence also yielded REVIEW. This supports the feasibility of evidence-aware deterministic release governance but does not establish production readiness or improved GenAI decision accuracy.
