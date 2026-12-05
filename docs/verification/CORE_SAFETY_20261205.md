# 🛡️ Core safety checkpoint: 2026-12-05

[💜 Project home](../../README.md) · [🧭 Completion tracker](../COMPLETION_TRACKER.md)

![Guarded workflow: successful inference retains a separate model record; handled failures return a degraded baseline.](../assets/guarded-workflow.svg)

## 🛠️ Changes

- rules-v2 requires explicit release_id and item_id. One bundle represents one release; mixed-release or missing-link evidence returns REVIEW.
- A Done claim and open blocker must share item_id to form a CRITICAL contradiction. An explicitly linked release blocker without that claim remains HIGH / NO-GO.
- Resolved/closed status overrides historical blocker priority and prose. Open normal-priority or unknown engineering statuses require REVIEW.
- GO requires matching item coverage, completed delivery records and resolved engineering records for all supplied items.
- Guarded provider transport, configuration, response-shape and validation failures return a labeled degraded deterministic result. Error output contains only an exception class, not URLs, credentials or response bodies.
- Guarded operational reasoning and attribution remain deterministic. A successful model response is retained in model_verdict for research; its claims are not certified as grounded. Raw-model failures still raise, preventing fallback results from being scored as successful model evaluations.

## 💾 Fixture versioning

The original evidence/sample_hydradb_results.json and September results are unchanged. The new evidence/linked_hydradb_results.json adds explicit relationship annotations for rules-v2; CLI, ablation and demo defaults now use it. These annotations are fixture metadata, not newly retrieved live evidence.

Running the original unlinked fixture with rules-v2 now yields REVIEW. Use the original baseline commit to reproduce historical rules-v1 behavior. Do not compare results across policy versions without identifying that change.

## 🧪 Verification

- pytest -q: 24 passed on Linux/Python in the development environment.
- Deterministic CLI passed: CRITICAL / NO-GO. Three-source ablation passed: both sources CRITICAL / NO-GO, Linear-only MEDIUM / REVIEW, GitHub-only HIGH / NO-GO.
- No live provider or database run was performed.

## ⚠️ Limits

This is a bounded core fix. Evidence freshness, authoritative completeness of a release's full item inventory, live relationship normalization, runtime policy configuration, factual-support ratings, persistence and full research evaluation remain open. GO describes the supplied matched items under rules-v2, not proof that an entire real release is ready.
