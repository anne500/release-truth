# ReleaseTruth v2 Upgrade Roadmap

## Product goal

Turn the current proof-of-concept into a portfolio-quality release-readiness agent that can answer:

> Which release commitments are contradicted by implementation, CI, deployment, or incident evidence, and what should the release manager do next?

## Target architecture

```text
Linear / GitHub / Slack / CI / Deployments
                 |
                 v
            HydraDB
   shared evidence and relations
                 |
                 v
     ReleaseTruth API / Orchestrator
  normalize -> match -> rules -> confidence
          |                 |
          v                 v
  Pipeshift model      InsForge
  explanation layer   policy + runs + audit
          |
          v
       RocketRide
  webhook and managed workflow
          |
          v
  Release Command Center
 evidence, risk, kill shot, actions, history
```

## Phase 1 — Honest, reproducible core

Deliverables:

- Refactor the Python agent into packages instead of one script.
- Define typed evidence, release item, contradiction, risk, and verdict contracts.
- Implement a deterministic risk engine.
- Add an offline seeded dataset with multiple scenarios.
- Add unit tests and a mutation test proving the verdict changes when evidence changes.
- Mark every integration as `live`, `fallback`, or `offline` in the result.

Acceptance criteria:

- `pytest` passes.
- At least 10 labeled scenarios are evaluated.
- No verdict is hardcoded by issue title or identifier.
- Removing or resolving the blocker changes CRITICAL / NO-GO to an appropriate lower-risk verdict.

## Phase 2 — Live HydraDB retrieval and kill shot

Deliverables:

- Implement the HydraDB client and normalize query results.
- Query the shared GitHub + Linear collection.
- Add explicit source scoping.
- Add an ablation runner for all-sources, Linear-only, and GitHub-only.
- Report answerability, false-ready risk, missing evidence, latency, and retrieved source count.

Acceptance criteria:

- The golden scenario is found from live or reproducibly seeded HydraDB data.
- The all-source run detects the contradiction.
- Linear-only appears ready or is explicitly insufficient.
- GitHub-only cannot tie the blocker to the committed release item.
- Results include source provenance and freshness.

## Phase 3 — Release Command Center

Deliverables:

- Build a React or Next.js judge-facing interface.
- Add release selector and Analyze button.
- Show the claimed status, actual evidence, risk, confidence, and recommendation.
- Add evidence cards with source, link, timestamp, score, and excerpt.
- Add source toggles and a Run Kill Shot button.
- Show the deterministic rule trace.
- Display `live`, `fallback`, or `offline` badges.

Acceptance criteria:

- A new viewer understands the contradiction within 15 seconds.
- The 90-second demo requires no terminal interaction.
- Source ablation visibly changes the result.
- No secret is exposed to the browser.

## Phase 4 — InsForge as the live control and audit plane

Deliverables:

- Create tables for policy profiles, analysis runs, evidence, verdicts, and actions.
- Add row-level security and service-side writes.
- Read risk thresholds and source requirements at runtime.
- Store every run and its evidence snapshot.
- Add a run-history view and policy editor.

Acceptance criteria:

- Editing a policy changes a subsequent run without code changes.
- Every verdict has an immutable evidence snapshot and policy version.
- The UI can show prior runs.
- Access rules prevent unauthorized cross-team visibility.

## Phase 5 — Pipeshift inference adapter

Deliverables:

- Add a provider interface for verdict explanation.
- Implement a Pipeshift OpenAI-compatible adapter when a verified endpoint is available.
- Add schema-constrained structured output.
- Add a clearly labeled fallback provider for local development.
- Record model, provider, latency, and token usage.

Acceptance criteria:

- The deterministic engine decides risk; the model explains it.
- Invalid or unavailable model output cannot change the deterministic verdict.
- Provider failure produces a usable verdict with a degraded explanation badge.

## Phase 6 — RocketRide managed workflow

Deliverables:

- Replace the hello-world pipeline with a real release-check pipeline.
- Accept a webhook request containing release identifier and source scope.
- Invoke the ReleaseTruth API or supported retrieval/tool path.
- Return structured JSON to the caller.
- Add trace screenshots and an exported pipeline definition.

Acceptance criteria:

- A webhook request triggers the complete analysis.
- The returned verdict matches the local/API verdict.
- RocketRide trace shows each load-bearing step.
- Retries are idempotent.

## Phase 7 — Safe remediation loop

Deliverables:

- Suggest next actions based on the contradiction.
- Add dry-run actions: reopen or create a Linear issue, comment on GitHub, and draft a release-blocker notification.
- Require explicit human approval before any write.
- Record action requests and outcomes in InsForge.

Acceptance criteria:

- No external write occurs without confirmation.
- Every action is tied to an evidence-backed verdict.
- Repeated requests are idempotent.

## Phase 8 — Evaluation, observability, and CI/CD

Deliverables:

- Add a labeled evaluation dataset and expected verdicts.
- Calculate precision, recall, false-ready rate, and source-ablation degradation.
- Add unit, integration, contract, and mutation tests.
- Add linting, type checking, secret scanning, and GitHub Actions.
- Add structured logs and latency/cost metrics.

Acceptance criteria:

- CI is green on every commit.
- The repository publishes an evaluation report.
- The system detects a deliberately introduced regression.
- Secrets and generated artifacts are excluded from Git.

## Phase 9 — Deployment and submission-grade media

Deliverables:

- Deploy the frontend and backend.
- Publish a public demo with a reproducible seeded mode.
- Record a 90-second product demo and a five-minute technical walkthrough.
- Add architecture diagrams, screenshots, and GIFs to the README.
- Publish a release tagged `v1.0.0`.

Acceptance criteria:

- A reviewer can open one URL and run the golden path.
- The app survives missing optional integrations using honest degraded modes.
- The repository can be reproduced from documented steps.

## Recommended implementation order

1. Phase 1: typed core, tests, evaluation dataset.
2. Phase 3: basic UI using offline data.
3. Phase 2: swap in live HydraDB retrieval.
4. Phase 4: persist policies and runs in InsForge.
5. Phase 5: add Pipeshift or provider adapter.
6. Phase 6: make RocketRide the real workflow entry point.
7. Phase 7: add safe actions.
8. Phase 8 and 9: harden, deploy, and package.

This order ensures that each stage remains demonstrable and avoids blocking the product on external service availability.
