# ReleaseTruth Thesis Inference Architecture

## Purpose

ReleaseTruth is evolving from a hackathon integration prototype into a reproducible research artifact for studying GenAI-assisted Build, Release, and Integration (BRI) engineering.

The central research problem is not tied to any one model vendor:

> Can an evidence-grounded agent detect contradictions between release commitments and current implementation evidence reliably enough to support GO / REVIEW / NO-GO decisions?

## Provider-independent architecture

```text
Linear ─┐
        ├──> HydraDB evidence bundle ───> ReleaseTruth Agent
GitHub ─┘                                      │
                                               ├── deterministic safety baseline
                                               │
                                               └── inference provider adapter
                                                     ├── Ollama + qwen3.5:4b  (primary local baseline)
                                                     ├── Gemini              (optional hosted comparison)
                                                     ├── OpenAI              (optional hosted comparison)
                                                     └── Pipeshift           (optional historical adapter)
                                                          │
                                                          v
                                              structured release verdict
                                                          │
                                                          v
                                              InsForge policy + audit history
```

RocketRide remains available as an optional orchestration experiment, but it is no longer required for ReleaseTruth correctness.

## Primary thesis baseline

The primary model baseline is local inference through Ollama:

```text
Provider: ollama
Model: qwen3.5:4b
Temperature: 0
Output: JSON
```

This baseline is preferred because it is reproducible, private, inexpensive, and independent of hosted inference quotas.

## Structured output contract

All providers implement the same model-facing contract:

```json
{
  "release_risk": "LOW | MEDIUM | HIGH | CRITICAL",
  "recommendation": "GO | REVIEW | NO-GO",
  "contradiction": "string",
  "sources_used": ["Linear", "GitHub"],
  "reasoning": "string"
}
```

ReleaseTruth adds provider metadata, baseline comparison, and decision mode to the final result.

## Decision modes

### deterministic

The rules engine alone produces the verdict. This is the no-LLM baseline.

### model

The model verdict is authoritative. This mode is useful for evaluating raw LLM decision quality.

### guarded

The deterministic risk and recommendation remain authoritative while the model supplies the evidence-grounded explanation. This is the default operational mode.

Guarded mode enables a useful research comparison without allowing malformed or inconsistent model output to weaken the release gate.

## Deterministic safety baseline

The current baseline implements four core cases:

| Evidence state | Risk | Recommendation |
|---|---|---|
| Linear Done + GitHub open blocker | CRITICAL | NO-GO |
| GitHub open blocker without matching Linear claim | HIGH | NO-GO |
| Missing one required source without blocker | MEDIUM | REVIEW |
| Both required sources present and no contradiction | LOW | GO |

This deliberately prevents a single-source GO decision.

## Source-ablation experiment

The script `scripts/run_ablation.py` reproduces the HydraDB kill-shot logic in a controlled experiment:

1. all sources;
2. Linear only;
3. GitHub only.

This allows measurement of how answerability and decision quality change as source evidence is removed.

Example:

```powershell
$env:PYTHONPATH="src"
python .\scripts\run_ablation.py --provider deterministic --decision-mode deterministic
python .\scripts\run_ablation.py --provider ollama --decision-mode model
python .\scripts\run_ablation.py --provider ollama --decision-mode guarded
```

## Model-provider experiment

The same evidence can be evaluated across providers without changing the ReleaseTruth decision contract:

```powershell
python .\src\release_truth_agent.py --provider ollama --decision-mode model
python .\src\release_truth_agent.py --provider gemini --decision-mode model
python .\src\release_truth_agent.py --provider openai --decision-mode model
```

Pipeshift remains supported through the OpenAI-compatible adapter, but it is no longer a required dependency.

## Candidate thesis metrics

ReleaseTruth can support experiments measuring:

- release-verdict accuracy;
- false-ready rate;
- false-block rate;
- structured-output validity;
- source-groundedness;
- citation/provenance completeness;
- model agreement with the deterministic baseline;
- sensitivity to single-source ablation;
- provider-to-provider consistency;
- latency;
- token usage and inference cost;
- local versus hosted inference trade-offs;
- policy sensitivity when InsForge rules change.

## Reproducibility principle

The thesis artifact should always remain runnable in three layers:

1. **deterministic** — no external model dependency;
2. **local model** — Ollama + qwen3.5:4b;
3. **hosted comparison** — Gemini/OpenAI/Pipeshift when credentials or credits are available.

This ensures that external service availability cannot invalidate the research artifact.
