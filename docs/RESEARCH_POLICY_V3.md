# 🔥 Research policy v3: evidence before release

[🏠 Project home](../README.md) · [🧪 Scenario register](../evaluation/SCENARIO_REGISTER.md) · [📋 Protocol](../evaluation/PROTOCOL_V1.md)

**Version:** `research-v3.0` · **Status:** 🟡 implemented as an opt-in offline research policy; assumptions and draft labels await human review.

This policy does not replace the existing rules-v2 CLI or change the September evidence. Its entry point is [research_policy.py](../src/releasetruth/research_policy.py), with a versioned [configuration](../policies/research-v3.json). Model providers are not connected to this policy yet.

## 🧭 Decision order

| Order | Rule | Outcome | Meaning |
|---|---|---|---|
| 1 | R01_SCOPE | 🟡 REVIEW | Require a release ID and a nonempty unique item inventory |
| 2 | R02_CLOCK | 🟡 REVIEW | Require an explicit timezone-aware evaluation time |
| 3 | R03_IDENTITY | 🟡 REVIEW | Reject unknown sources, missing record IDs, mixed releases and undeclared items |
| 4 | R04_CONFLICT | 🟡 REVIEW | Reconcile conflicting snapshots or contradictory delivery statuses before deciding |
| 5 | R05_CONTRADICTION | 🛑 CRITICAL / NO-GO | Fresh Done and fresh open blocker refer to the same item |
| 6 | R06_BLOCKER | 🛑 HIGH / NO-GO | A fresh release blocker remains without a matching fresh Done claim |
| 7 | R07_FRESHNESS | 🟡 REVIEW | Missing, invalid, stale or too-far-future observations prevent GO |
| 8 | R08_COVERAGE | 🟡 REVIEW | Every declared item needs both Linear and GitHub evidence |
| 9 | R09_DELIVERY | 🟡 REVIEW | Every delivery status must be Done |
| 10 | R10_ENGINEERING | 🟡 REVIEW | All supplied engineering records must have a resolved status |
| 11 | R11_READY | 🟢 LOW / GO | The supplied inventory passes all preceding checks |

Invalid identity or conflict takes precedence over blocker inference: the bundle must be reconciled. Otherwise a fresh known blocker can produce NO-GO even when another record is stale or a source is missing. A stale blocker alone does not establish a current blocker, and it never justifies GO.

## ⏱️ Freshness assumptions

| Setting | Draft value | Boundary |
|---|---|---|
| Maximum observation age | 86,400 seconds / 24 hours | Exactly 24 hours is accepted |
| Future clock tolerance | 300 seconds / 5 minutes | Exactly 5 minutes ahead is accepted |
| Timestamp field | `observed_at` | Source state observation time, not issue creation time |
| Reference clock | Bundle `as_of` | Fixed explicitly; never silently taken from the wall clock |
| Time zone | Required | Offsets are normalized to UTC |

These are chosen research defaults, not empirically validated production thresholds. A new threshold requires a separately versioned policy and explicit expected labels. The frozen test clock is `2026-12-05T12:00:00Z`; it is simulation context, not a claim that a live run happened then.

## 🔗 Identity and completeness

- `release_id` and `item_id` are explicit and case-sensitive after trimming. Titles and prose never create a relationship.
- `source_record_id` is namespaced by source; the same ID cannot silently refer to two items.
- Exact structured duplicates are deduplicated. Different timestamps or structured states for the same source ID require upstream reconciliation, even if one snapshot is stale. No automatic latest-wins rule is assumed.
- Several distinct GitHub records may refer to one item. A closed record does not cancel a separate open blocker.
- Multiple fresh Linear records for an item must agree on status.
- The declared inventory is caller-supplied. The evaluator cannot prove that the real release has no omitted items or hidden blockers.

## 🛡️ Status and untrusted text

Open engineering statuses: `open`, `reopened`, `in progress`, `todo`, `to do`. Blocker priorities: `blocker`, `release blocker`. A blocking decision requires both an active status and an explicit blocker priority.

Closed engineering statuses: `closed`, `resolved`, `done`. Closed status overrides historical blocker priority. Other statuses, including a normal-priority open issue, require REVIEW. Linear completion is `done` only. Source/status/priority case and surrounding whitespace are normalized.

`supporting_text` is retained as untrusted evidence. It cannot override IDs, dates, statuses or priorities. This is a deterministic boundary, not a demonstrated LLM prompt-injection defense.

## 💾 Decision record

Each result includes the policy version, risk, recommendation, rule ID, explanation, supporting source-record IDs, and excluded stale/invalid-time record IDs. This is a traceable local decision record, not yet immutable database persistence.

Malformed input schemas and invalid policy configurations raise validation errors. They are not counted as successful verdicts or silently converted into ready decisions.
