# 🔥 ReleaseTruth visual guide

[← Project home](../README.md) · [🎨 Theme specification](../VISUAL_STYLE.md) · [🧭 Completion tracker](COMPLETION_TRACKER.md)

## 🧭 Choose your reading route

| Reader | Route | What to look for |
|---|---|---|
| 👋 First-time visitor | Overview → contradiction example → current workflow | Why matching cross-system evidence matters |
| 🛠️ Engineer | Setup → decision rules → safety verification | Explicit IDs, verdict semantics and fallback behavior |
| 🎓 Research reviewer | Historical ablation → experiment plan → tracker | Verified claims, policy versions and remaining evaluation gaps |

## 🔥 Project overview

![ReleaseTruth overview with hackathon origin and three decision outcomes.](assets/readme-overview.svg)

Orange introduces the problem, muted green identifies the recorded engineering checkpoint, and olive-lime marks research. Charcoal and white echo the event poster. Outcome cards use GO, REVIEW and NO-GO labels as well as color.

## 🛡️ Current guarded workflow

![Current core branches after a provider attempt into a separate model record or a degraded baseline.](assets/guarded-workflow.svg)

The policy produces the baseline first. Model success adds a separate research response; a handled model failure returns a degraded baseline. Neither path replaces deterministic operational reasoning with an unverified model claim.

## 🗺️ Completion map

![Six areas of work with historical, implemented, partial and pending labels.](assets/completion-map.svg)

This is a status map, not a percentage-complete chart. Card sizes do not represent effort, duration or completion. Consult the tracker for acceptance evidence.

## 📸 Evidence stays evidence

Original screenshots and September experiment records retain their appearance. They document historical observations rather than current service availability. The updated theme applies to explanatory material, not to alterations of captured results.
