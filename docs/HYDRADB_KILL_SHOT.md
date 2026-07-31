# HydraDB Kill Shot

## Purpose

The ReleaseTruth demo must prove that its answer depends on multiple connected sources rather than a hardcoded rule or a single-system lookup.

The impossible question is:

> Which release items marked Done in Linear are contradicted by open GitHub issues showing incomplete implementation?

ReleaseTruth demonstrates this with three HydraDB retrieval scopes.

---

## 1. Full cross-source retrieval

**Scope**

```text
default-tenant / release-truth-demo
```

**Evidence retrieved**

- Linear issue `REL-6`, `ReleaseTruth production integrations`
  - Status: `Done`
  - Priority: `Urgent`
  - Delivery claim: approved for the production demo
- GitHub issue `ReleaseTruth production integrations incomplete`
  - Status: `Open`
  - Priority: `Release blocker`
  - Implementation evidence: required integrations and the final production workflow remain incomplete

**Result**

```text
Contradiction detected
Release risk: CRITICAL
Recommendation: NO-GO
```

![Full HydraDB cross-source result](screenshots/06-hydradb-full-cross-source-result.png)

---

## 2. GitHub-only ablation

**Scope**

```text
default-tenant / multi-agent-study-guide
```

The same query returns the open GitHub blocker, but the Linear delivery commitment disappears.

**Observed degradation**

- One relevant chunk retrieved
- GitHub blocker visible
- Linear `REL-6`, `Done`, `Urgent`, and the production approval claim absent
- The system cannot prove that the blocker contradicts an official delivery commitment

![HydraDB GitHub-only kill shot](screenshots/07-hydradb-kill-shot-github-only.png)

---

## 3. Linear-only ablation

**Scope**

```text
default-tenant / ReleaseTruth
```

The same query returns the Linear delivery claim but no current GitHub blocker.

**Observed degradation**

- Linear reports the production integrations as `Done`
- The production demo appears approved
- The open engineering blocker is absent
- A release manager using this source alone could reach a false-ready conclusion

![HydraDB Linear-only kill shot](screenshots/08-hydradb-kill-shot-linear-only.png)

---

## Comparison

| Retrieval scope | What HydraDB can see | What is missing | Decision quality |
|---|---|---|---|
| Linear + GitHub | Delivery claim and implementation blocker | Nothing material | Contradiction is provable; `CRITICAL / NO-GO` |
| GitHub only | Open release blocker | Official Linear delivery commitment | Blocker is visible, but the contradiction cannot be tied to a release claim |
| Linear only | `Done` and approved delivery claim | Current GitHub implementation blocker | Release can falsely appear ready |

## Why this is the kill shot

The useful answer exists only when HydraDB retrieves evidence from both connected systems.

```text
Linear + GitHub
→ contradiction found
→ CRITICAL / NO-GO

GitHub only
→ blocker remains
→ delivery commitment disappears
→ answer degrades

Linear only
→ Done claim remains
→ blocker disappears
→ false-ready risk
```

This demonstrates that ReleaseTruth is not a wrapper around one API and is not returning a predetermined verdict. The release decision changes because the available evidence changes.

## 20-second demo narration

> With both Linear and GitHub connected, HydraDB exposes a critical contradiction: the release is marked Done, but implementation evidence still shows an open release blocker. When I scope the same query to GitHub only, the delivery commitment disappears. When I scope it to Linear only, the blocker disappears and the release appears ready. The NO-GO decision is only possible from the cross-source graph.
