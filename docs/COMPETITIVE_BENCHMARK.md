# Competitive Benchmark: Agents You Love 2

This document benchmarks ReleaseTruth against the publicly available hackathon repositories shared after the event. The goal is not to copy another project; it is to identify the product, engineering, and demo standards ReleaseTruth must meet to become a credible portfolio-quality system.

## What strong submissions did well

### 1. They had one memorable question

The strongest projects were framed around a question that no single system could answer:

- VibePairing: who should I team with at my next event?
- Drifty: what was promised in Slack but never executed in Linear?
- Witness: what high-leverage work was done for someone else but never credited?
- GhostThread: which customer complaints never became tracked work?

ReleaseTruth's equivalent question is:

> Which release items marked Done are contradicted by implementation, test, deployment, or incident evidence in other systems?

This is a strong premise and should remain the center of the product.

### 2. They made the cross-source join visibly load-bearing

Top projects included a source toggle or kill-shot mode that reran the same question with one connector removed. The answer either degraded, became unanswerable, or became confidently wrong. Some projects computed measurable degradation metrics rather than merely describing the effect.

ReleaseTruth must show:

- All sources: detects the contradiction and returns NO-GO.
- Linear only: sees a Done item and falsely appears ready.
- GitHub only: sees a blocker but cannot connect it to the committed delivery item.
- Optional additional sources: CI, Slack, Gmail, monitoring, or deployment evidence increase confidence and reduce ambiguity.

### 3. They separated deterministic decisions from language generation

Several projects used deterministic rules, SQL joins, or explicit scoring for correctness-critical decisions and used an LLM only for extraction or explanation. This made the systems easier to test and safer to demo.

ReleaseTruth should follow the same pattern:

1. Normalize source evidence.
2. Apply explicit release-readiness rules.
3. Calculate risk and confidence deterministically.
4. Use the model only to explain the verdict and summarize evidence.

### 4. They were honest about what was live

Strong repositories clearly distinguished:

- live integration;
- deterministic fallback;
- local demo mode;
- dry-run actions;
- missing or partially implemented sponsor integrations.

ReleaseTruth must never imply that Pipeshift, RocketRide, or InsForge is load-bearing unless the runtime path genuinely calls it. Every UI result should show a provider badge such as `live`, `fallback`, or `offline`.

### 5. They had a judge-facing interface

The strongest demos had a visible product experience: source toggles, evidence drawers, confidence, actions, run history, metrics, or an interactive visual. A terminal-only output is useful for testing but not sufficient for a memorable product demonstration.

ReleaseTruth needs a Release Command Center that shows:

- release item and claimed status;
- contradictory evidence cards;
- risk level and GO/NO-GO decision;
- source provenance and freshness;
- source ablation controls;
- deterministic rule trace;
- suggested action;
- prior run history.

### 6. They supported repeatable evaluation

High-quality submissions included tests, backtests, validation datasets, mutation tests, or explicit expected counts. The best projects demonstrated that their answer changes when the underlying data changes.

ReleaseTruth should ship a labeled evaluation pack with at least:

- true contradiction;
- resolved blocker;
- stale issue with newer deployment evidence;
- ambiguous naming collision;
- missing source;
- partial implementation;
- false positive prevention;
- source freshness conflict;
- multiple release candidates;
- emergency override with required approval.

## Current ReleaseTruth position

### Strengths

- Clear enterprise problem with direct relevance to release engineering.
- Successful HydraDB cross-source retrieval across Linear and GitHub.
- A concrete contradiction scenario and an understandable CRITICAL / NO-GO result.
- A working local proof-of-concept.
- Public repository, project description, pitch script, and deck.

### Gaps

- No unified web application.
- Current local mode uses captured evidence rather than a generalized live retrieval path.
- RocketRide is not yet orchestrating the complete workflow.
- Pipeshift is not yet a verified live inference dependency.
- InsForge is represented as a policy file rather than a live policy and audit backend.
- Only one golden-path scenario exists.
- No automated evaluation, source-ablation metrics, mutation tests, or CI.
- No persistent run history, action workflow, authentication, or audit log.
- No public deployed demo URL.

## Target standard

ReleaseTruth v2 should be demonstrable as a real product rather than a hackathon artifact:

- live or reproducibly seeded multi-source data;
- one-click analysis;
- transparent deterministic risk engine;
- source ablation and measurable degradation;
- evidence citations and freshness;
- persistent policies and run history;
- safe dry-run remediation actions;
- automated tests and evaluation;
- deployed frontend and API;
- honest fallback behavior;
- a 90-second golden path and a deeper five-minute technical demo.
