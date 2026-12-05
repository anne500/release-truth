# 🧪 Research preparation checkpoint: 2026-12-05

[🔥 Project home](../../README.md) · [🧭 Tracker](../COMPLETION_TRACKER.md) · [📜 Policy](../RESEARCH_POLICY_V3.md) · [📊 Cases](../../evaluation/SCENARIO_REGISTER.md)

| Check | Result | Interpretation |
|---|---|---|
| 🟢 Offline regression suite | **55 passed** | Original 24 core tests plus 31 research-policy test instances |
| 🟢 Dataset conformance | **120 / 120 conditions matched** | 30 synthetic development cases × 4 scopes; not independent model accuracy |
| 🟢 Allocation | **10 + 10 + 5 + 5** | Contradiction, clean, incomplete, ambiguous/adversarial categories |
| 🟢 Historical preservation | Original September evidence unchanged | rules-v2 CLI also remains the default |
| ⚪ Human review | **Pending** | Draft-label-free inputs and blank rating template provided |
| ⚪ Model experiments | **Not run** | No Qwen/hosted-provider success, grounding or latency result is claimed |

## 🛠️ What was checked

- Fixed-clock freshness includes the 24-hour and five-minute boundaries and rejects observations one second outside them.
- Missing/malformed/timezone-free timestamps cannot support GO.
- Fresh blockers remain NO-GO when the Done claim is stale.
- Conflicting snapshots and delivery claims require reconciliation.
- Record order, exact duplicates and untrusted prose do not change structured decisions.
- Closing the active blocker changes the example from NO-GO to GO.
- Case-sensitive identity, unknown source/record provenance and omitted inventory coverage are checked.
- Invalid schema/configuration is rejected instead of being silently ignored.

## 💾 Reproduce and inspect

```powershell
pytest -q
python scripts/evaluate_research.py --output evaluation/conformance-v1.json
```

[Raw conformance report](../../evaluation/conformance-v1.json) includes every expected/actual pair and rule ID. [Manifest](../../evaluation/manifest-v1.json) identifies exact candidate files by SHA-256, including the reference evaluator and protocol.

A passing synthetic check means the reference implementation follows the draft specification on these inputs. The same development process authored the cases and code; no held-out or independent evaluation was performed. Human review, revised versions if needed, model integration, policy-sensitivity experiments and independently authored cases remain next steps.
