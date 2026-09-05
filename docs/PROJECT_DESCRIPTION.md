# ReleaseTruth

## Evidence-grounded release readiness for Build, Release, and Integration engineering

**Tagline:** Truth before release.

ReleaseTruth is an AI-assisted release-readiness system that verifies whether a product is genuinely ready for production by comparing delivery claims with current engineering evidence. Instead of trusting a single status field, it retrieves evidence across systems, detects contradictions, applies explicit release policy, and produces an auditable **GO**, **REVIEW**, or **NO-GO** recommendation.

ReleaseTruth began as an Agents You Love 2 hackathon prototype and is now being developed as a reproducible research artifact for a PhD study of GenAI-assisted Build, Release, and Integration (BRI) engineering.

The inference layer is provider-independent. The primary thesis baseline is local **Ollama + qwen3.5:4b**, with optional comparison providers including Gemini, OpenAI, and Pipeshift.

---

## 1. Research problem

Release decisions are distributed across multiple systems.

A planning item may be marked **Done** while the corresponding implementation issue remains open. CI may still be failing after a release checklist is complete. A deployment may be approved while unresolved engineering evidence says otherwise.

Each source can look internally consistent while the overall release decision is wrong because the truth is distributed.

The central ReleaseTruth question is:

> **Which release items marked Done in Linear are contradicted by open GitHub issues showing incomplete implementation?**

This question cannot be answered correctly from either source alone.

- Linear provides the official delivery claim.
- GitHub provides current implementation evidence.
- The contradiction only becomes visible when both are examined together.

This cross-source dependency makes ReleaseTruth suitable for studying whether GenAI can improve BRI decision quality without hiding provenance or policy.

---

## 2. Demonstrated scenario

### Linear delivery claim

- Issue: `REL-6`
- Title: `ReleaseTruth production integrations`
- Status: `Done`
- Priority: `Urgent`
- Claim: approved for the production demo

### GitHub implementation evidence

- Issue: `ReleaseTruth production integrations incomplete`
- Status: `Open`
- Priority: `Release blocker`
- Evidence: implementation work remained incomplete

### Cross-source result

```text
Release risk: CRITICAL
Recommendation: NO-GO
```

The result is not based on the title or identifier of a specific issue. It follows from the policy that a Done delivery claim directly contradicted by an open engineering blocker is a critical release risk.

---

## 3. Thesis architecture

![ReleaseTruth thesis architecture](./release-truth-thesis-architecture.svg)

```text
Linear ─┐
        ├──> HydraDB evidence bundle ───> ReleaseTruth Agent
GitHub ─┘                                      │
                                               ├── deterministic safety baseline
                                               │
                                               └── inference provider adapter
                                                     ├── Ollama + qwen3.5:4b
                                                     ├── Gemini
                                                     ├── OpenAI
                                                     └── Pipeshift (optional)
                                                          │
                                                          v
                                              structured release verdict
                                                          │
                                                          v
                                              InsForge policy + audit history
```

RocketRide remains available as an optional orchestration experiment but is not required for ReleaseTruth correctness.

---

## 4. Provider-independent inference

The original prototype used Pipeshift as the planned inference layer. For the thesis, inference has been refactored behind a common provider interface so the experiment is not dependent on one commercial platform, one billing model, or one hosted endpoint.

All providers implement the same logical operation:

```text
EvidenceRecord[] -> ModelVerdict
```

The supported provider adapters are:

- `ollama` — primary local thesis baseline using `qwen3.5:4b`;
- `gemini` — optional hosted comparison;
- `openai` — optional hosted comparison;
- `pipeshift` — optional OpenAI-compatible historical adapter.

The common model-facing output contract is:

```json
{
  "release_risk": "LOW | MEDIUM | HIGH | CRITICAL",
  "recommendation": "GO | REVIEW | NO-GO",
  "contradiction": "string",
  "sources_used": ["Linear", "GitHub"],
  "reasoning": "string"
}
```

This makes model-to-model comparison possible without changing the rest of the ReleaseTruth system.

---

## 5. Decision modes

ReleaseTruth supports three decision modes.

### 5.1 Deterministic mode

A policy-based rules engine produces the verdict with no LLM dependency. This is the reproducible baseline.

### 5.2 Model mode

The model output is authoritative. This mode is intended for research measurement of raw LLM decision quality.

### 5.3 Guarded mode

The deterministic engine remains authoritative for risk and recommendation while the model produces the evidence-grounded explanation. This is the default operational mode.

Guarded mode allows model reasoning to be studied without allowing a malformed or inconsistent response to weaken the release gate.

---

## 6. Deterministic safety baseline

The current policy implements four core cases:

| Evidence state | Risk | Recommendation |
|---|---|---|
| Linear Done + GitHub open blocker | CRITICAL | NO-GO |
| GitHub open blocker without matching Linear claim | HIGH | NO-GO |
| One required source missing without known blocker | MEDIUM | REVIEW |
| Linear and GitHub present with no contradiction | LOW | GO |

The baseline deliberately prevents a single-source GO decision.

This is important for the thesis because the deterministic engine provides a stable reference against which LLM behavior can be evaluated.

---

## 7. HydraDB cross-source evidence

HydraDB was used to synchronize Linear and GitHub into the shared collection:

```text
default-tenant / release-truth-demo
```

The live query demonstrated that both contradictory records could be retrieved together.

The source-ablation or kill-shot experiment then removed one source at a time:

```text
Linear + GitHub
→ delivery claim + blocker visible
→ contradiction provable

Linear only
→ Done claim remains
→ blocker disappears

GitHub only
→ blocker remains
→ official delivery commitment disappears
```

Read the full [HydraDB kill-shot walkthrough](HYDRADB_KILL_SHOT.md).

The same ablation experiment is now reproducible in code through `scripts/run_ablation.py`.

---

## 8. InsForge policy and audit plane

InsForge was verified as a live governance and audit layer.

The production project contains:

- intent profile `release-truth-v1`;
- required sources `Linear` and `GitHub`;
- explicit release policy;
- fixed risk and recommendation vocabularies;
- a stored `REL-6` `CRITICAL / NO-GO` analysis run.

This allows ReleaseTruth policy to be treated as data rather than hidden prompt logic.

Read the [InsForge control-plane walkthrough](INSFORGE_CONTROL_PLANE.md).

For the thesis, InsForge can support policy-version experiments such as changing source requirements or release thresholds and measuring how verdicts change.

---

## 9. Ollama + Qwen primary baseline

The primary thesis inference configuration is:

```text
Runtime: Ollama
Model: qwen3.5:4b
Temperature: 0
Response format: JSON
```

This choice provides several research advantages:

- reproducible local execution;
- no dependence on hosted credits or rate limits;
- no per-request inference cost;
- stable model/version control;
- privacy for future enterprise or synthetic release datasets;
- easy comparison with other models using the same provider contract.

The Ollama adapter calls the local `/api/chat` endpoint and requests JSON output.

---

## 10. Reproducible execution

### Install

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

### Deterministic baseline

```powershell
python .\src\release_truth_agent.py `
  --provider ollama `
  --decision-mode deterministic `
  --evidence .\evidence\sample_hydradb_results.json
```

### Local Qwen guarded mode

```powershell
ollama pull qwen3.5:4b
python .\src\release_truth_agent.py `
  --provider ollama `
  --decision-mode guarded `
  --evidence .\evidence\sample_hydradb_results.json
```

### Raw local model mode

```powershell
python .\src\release_truth_agent.py `
  --provider ollama `
  --decision-mode model `
  --evidence .\evidence\sample_hydradb_results.json
```

### Source ablation

```powershell
$env:PYTHONPATH="src"
python .\scripts\run_ablation.py --provider deterministic --decision-mode deterministic
python .\scripts\run_ablation.py --provider ollama --decision-mode model
python .\scripts\run_ablation.py --provider ollama --decision-mode guarded
```

### Tests

```powershell
pytest
```

---

## 11. Candidate thesis experiments

ReleaseTruth can support controlled experiments in several dimensions.

### 11.1 Source ablation

Compare all-source, Linear-only, and GitHub-only evidence.

Potential measurements:

- answerability;
- false-ready rate;
- release-verdict changes;
- explanation groundedness.

### 11.2 Model-provider consistency

Run the same evidence through:

- Ollama / Qwen;
- Gemini;
- OpenAI;
- Pipeshift when available.

Potential measurements:

- risk-class agreement;
- recommendation agreement;
- reasoning consistency;
- JSON validity;
- latency;
- cost.

### 11.3 Guarded versus raw-agent decisioning

Compare:

- deterministic policy baseline;
- raw model verdict;
- guarded model explanation with deterministic gate.

This can measure whether LLM reasoning improves explanation quality without introducing unsafe release decisions.

### 11.4 Policy sensitivity

Modify InsForge policy parameters such as required sources or conflict rules and evaluate whether the system reacts consistently.

### 11.5 Evidence perturbation

Resolve the GitHub blocker, remove the Linear Done claim, change issue priority, or introduce stale evidence and verify that the verdict changes appropriately.

---

## 12. Candidate evaluation metrics

Possible thesis metrics include:

- verdict accuracy;
- false-ready rate;
- false-block rate;
- precision and recall for contradiction detection;
- source-groundedness;
- provenance completeness;
- model agreement with deterministic policy;
- provider-to-provider agreement;
- structured-output validity;
- latency;
- token usage;
- inference cost;
- source-ablation degradation;
- policy sensitivity.

---

## 13. Safety and auditability

ReleaseTruth is designed for high-trust operational use.

Each decision should preserve:

- release identifier;
- timestamp;
- source scope;
- evidence records;
- policy version;
- deterministic baseline;
- model provider and model identifier;
- decision mode;
- model/baseline agreement;
- final risk and recommendation;
- human approval or override when applicable.

The core system does not automatically modify external systems. Remediation actions should remain human-approved and auditable.

---

## 14. Historical platform integrations

The repository retains artifacts from the original hackathon prototype:

- HydraDB live cross-source retrieval and kill-shot screenshots;
- InsForge live intent and audit records;
- RocketRide webhook/orchestration experiments;
- Pipeshift serverless model configuration and optional adapter.

These are valuable as implementation history and future comparison paths, but the thesis artifact no longer depends on Pipeshift credits or RocketRide availability.

---

## 15. Why ReleaseTruth matters

ReleaseTruth changes release management from status aggregation to evidence verification.

Potential operational impact includes:

- preventing false-ready releases;
- reducing incidents caused by incomplete implementation;
- exposing contradictions before deployment;
- reducing manual reconciliation across planning and engineering systems;
- creating an auditable definition of done;
- supporting release-governance research in safety-critical or regulated environments.

The same architecture can later incorporate CI, deployment, incident, observability, Slack, Jira, or change-management evidence.

---

## 16. Core principle

> **Do not release because one system says Done. Release when the evidence agrees.**
