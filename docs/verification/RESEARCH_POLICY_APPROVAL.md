# ✅ Research policy baseline approval

Anne approved the 24-hour observation freshness baseline and separate shorter-window sensitivity experiments, then explicitly accepted the four remaining rules in the ReleaseTruth completion conversation after reporting Windows verification at `274ee22`.

| Assumption | Decision |
|---|---|
| Freshness | Retain 24 hours as the research baseline; shorter windows are separate sensitivity experiments |
| Future clock tolerance | Accept timestamps up to five minutes ahead |
| Conflicting snapshots | Return REVIEW |
| GO coverage | Require both sources for every declared release item |
| Fresh linked blocker | Return NO-GO despite other missing evidence, provided earlier identity/conflict checks do not prevent interpreting it |

This records approval of these baseline assumptions, not independent scenario labels, model results or production safety validation. The frozen `rt-synthetic-v1.0` candidate, its manifest and the `research-v3.0` policy bytes are unchanged. Other detailed semantics remain as documented and can be flagged during scenario review.

Windows verification reported by Anne: 72 tests passed in 0.92 seconds; pilot plan reported two planned calls and zero executed calls. Human scenario ratings and actual model evaluation remain pending.

[Policy](../RESEARCH_POLICY_V3.md) · [Review protocol](../../evaluation/PROTOCOL_V1.md)
