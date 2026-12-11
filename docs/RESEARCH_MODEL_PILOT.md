# 🔥 Research-v3 Qwen pilot

[Project home](../README.md) · [Policy](RESEARCH_POLICY_V3.md) · [Review protocol](../evaluation/PROTOCOL_V1.md)

## 🛡️ Current output acceptance

[Research output v2](RESEARCH_OUTPUT_V2.md) rejects invalid citation IDs while preserving raw model evidence. Rejections return a nonzero exit; the summary separates citation rejection from execution/parse failures. Valid citation IDs do not prove factual support. Historical December pilot files retain the original contract.

## 🎯 What this checkpoint adds

A separate, opt-in Ollama runner sends the complete research-v3 policy, release inventory, fixed clock and structured evidence to Qwen. Draft labels, case titles and rationales are excluded from the prompt. The existing rules-v2 CLI and frozen research candidate are unchanged.

| Mode | Actual call | Recorded final decision |
|---|---|---|
| 🧠 model | One Ollama request | Parsed model result, or null on failure |
| 🛡️ guarded | A separate Ollama request | Deterministic research-v3 baseline, with model output stored separately |

This is an engineering pilot, not the repeated 30-case final evaluation. At most three selected cases may be used per pilot. The default is one case, one source condition, two calls total. No repeated or independent model result is implied by the offline tests.

## 🧪 Verified engineering checks

- 72 tests passed in the development environment: the previous 55 plus 17 pilot tests.
- Dry-run command planned two calls and executed zero.
- Tests cover policy/context inclusion, draft-answer exclusion, real separate-call orchestration with mocked transport, invalid JSON/schema, connection failure, wrong citation IDs, overwrite rejection and interrupted journal records.
- Model factual support is always marked `not_reviewed`. Existing citation IDs alone do not prove support.
- [Policy approval](verification/RESEARCH_POLICY_APPROVAL.md) is recorded. [RT-002 guided ratings](verification/RT002_GUIDED_REVIEW.md) are AI-assisted, user-approved; independent scenario ratings remain pending.
- [Bounded live pilot](verification/BOUNDED_PILOT_SUBMISSION_20261210.md): 12 actual calls across three scenarios/six conditions, with original artifacts and documented citation/semantic failures.

## 🚀 Windows steps after this change is merged

First update your clean local checkout and activate its environment. Then plan without calling Ollama:

```powershell
python scripts/run_research_pilot.py
```

Expected: `planned_model_calls: 2`, `executed_model_calls: 0`.

After the policy review, an initial plumbing pilot can be run locally. This does not replace independent scenario labeling or the final evaluation:

```powershell
ollama list
$pilotOutput = Join-Path "results" ("qwen-pilot-" + (Get-Date -Format "yyyyMMdd-HHmmss"))
python scripts/run_research_pilot.py --execute --output $pilotOutput
Get-Content (Join-Path $pilotOutput "summary.json")
```

The requested model is `qwen3.5:4b`, thinking disabled, temperature 0, maximum 768 generated tokens. Default request timeout is 300 seconds. An unavailable model/server is recorded as a failed call; it is not a successful model answer. No auto-retry is performed.

## 💾 Preserved evidence

Each new run directory contains:

- `manifest.json`: exact requests, input and code hashes, policy/model configuration, timestamp, commit and dirty-tree status.
- `attempts.jsonl`: durable started/completed records, raw response JSON, parsed answer, baseline/final decision, validation flags, available token counts, elapsed time and error class.
- `summary.json`: attempted and failed calls, with review and repeated-evaluation status explicitly pending.

Outputs are under ignored `results/` and are not automatically published. A started record without completion identifies an interruption. Inspect it before intentionally starting a new run; the runner does not silently resume or duplicate calls. Existing output directories are never overwritten. This is run preservation, not a claim of exactly-once remote execution.

## ▶ Remaining

1. Collect independent labels and factual-support review.
2. The bounded pilot is complete; preserve its outputs and integrate the findings into the submission.
3. Add the reviewed-label evaluation runner, repetitions, groundedness review and final metrics.
4. Preserve held-out evaluation boundaries and keep pilot observations separate from final results.
