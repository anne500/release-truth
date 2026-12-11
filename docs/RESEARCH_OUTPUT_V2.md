# 🛡️ Research output v2: reject invalid citations

[Project home](../README.md) · [Pilot guide](RESEARCH_MODEL_PILOT.md) · [Observed failures](verification/BOUNDED_PILOT_SUBMISSION_20261210.md)

The December pilot produced ten schema-valid model responses with citation IDs absent from the supplied evidence. The original runner recorded `citation_ids_valid: false` but still accepted the raw response as `final` and counted it as successful. The new `research-output-v2` contract rejects those responses at the output boundary.

| Input / mode | New behavior |
|---|---|
| Invalid citation, raw model | `final: null`, `error_type: InvalidCitationError` |
| Invalid citation, guarded | Preserve policy final; `degraded: true` and the same error type |
| Valid citation IDs | Accept the model result in raw mode; retain policy final in guarded mode; support remains unreviewed |
| Transport / parse failure | Existing failure handling remains in effect |

Every result, run plan and summary identifies `output_contract_version: research-output-v2`. `raw_response` and `parsed_model` retain the untouched model response even when it is rejected. `invalid_citation_ids` lists the exact unmatched IDs. No citation is repaired by guessing its source and no automatic retry is added.

The runner distinguishes `schema_valid_calls`, `citation_rejected_calls`, and `execution_or_parse_failed_calls`. `failed_model_calls` includes execution/parse failures and citation rejection. A rejected output causes a nonzero runner exit, including when the guard successfully retains its baseline. Console messages explicitly say that factual support remains unreviewed.

## 🔎 Research comparison boundaries

The prompt, research-v3 policy and frozen dataset are unchanged. Output acceptance has changed, so new results must not be pooled silently with the original pilot's accepted-final results. Historical run artifacts remain unchanged. Their manifests pin the old implementation for reproduction.

For model-behavior analysis, use the preserved `parsed_model` even when `final` is null, and report rejection separately. For accepted-output analysis, rejected attempts remain in the denominator and must not become correct answers or disappear from the sample. Guarded decisions still come from the deterministic policy by construction.

## ⚠️ What this check does not prove

- A real citation ID can still be attached to an unsupported claim. This is membership validation, not factual-support certification.
- Empty citation lists pass this membership check. Citation completeness and required support remain separate work.
- The gate does not validate risk/rule consistency or solve the model's observed matching and freshness errors.
- The two empty-evidence pilot responses remain accepted by this check despite their wrong policy decisions. Guarded final decisions continue to use the baseline.
- This applies to the separate research runner, not the default rules-v2 CLI or an unbuilt web UI.

## 🧪 Regression verification

`tests/test_citation_boundary.py` replays all twelve saved provider responses through the new output path without model inference. It checks request preservation, rejection of the ten invalid-citation responses, unchanged raw evidence, and the two empty-citation results. Additional tests show that known IDs do not certify an unsupported GO and that summary counts separate rejection from execution failure.

Run `pytest -q`, `python scripts/evaluate_research.py`, and `python scripts/run_research_pilot.py` before collecting new live evidence. These are offline verification commands. The live provider has not been rerun for this change.

Verified in the development environment: **86 tests passed** (including twelve saved-response replays), **120/120** unchanged offline policy conditions passed, and the pilot dry run planned two calls and executed zero. No fresh live model result is claimed.
