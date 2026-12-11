# 🔥 Qwen research-v3 pilot: December 10, 2026

[Project home](../../README.md) · [Completion tracker](../COMPLETION_TRACKER.md) · [Runner guide](../RESEARCH_MODEL_PILOT.md)

## Result

🟢 Two actual Ollama calls completed with valid JSON and schema.
🟠 Both model responses missed the matching Linear Done claim, selected HIGH / R06_BLOCKER instead of CRITICAL / R05_CONTRADICTION, and cited an invalid source-record ID.
🛡️ The guarded final decision preserved the deterministic CRITICAL / NO-GO result.

This is a single synthetic development condition, RT-001 with all sources, executed once in each mode. It is an engineering pilot, not independent validation or the final repeated evaluation.

## Provenance

- User-run Windows pilot uploaded as `qwen-pilot-20261210-165006.zip` (4,364 bytes).
- ZIP SHA-256: `be1464eb3b8a2cb359b64f30b4188514a5d81dcf84415a24c20154694cb76239`.
- Manifest start: 2026-12-11T00:50:08.298691+00:00, corresponding to December 10 at 4:50 PM Pacific.
- Recorded checkout: `d24a528b62b97a757c4566f5456b81fb0a410746`, working tree clean.
- Requested and returned model: `qwen3.5:4b`; local Ollama; temperature 0; thinking disabled; generation cap 768; timeout 300 seconds.
- All six recorded dataset/policy/prompt/implementation SHA-256 values match the files retrieved from that GitHub commit.
- Exactly two planned IDs each have one started and one completed event. Separate responses have distinct provider timestamps.
- Both request hashes match: `e57b288379bff2a8dbcb7b8de8c755fb0440308c8d00d22952e9e3a278595e77`.

## Outcomes

| Measure | Raw model mode | Guarded mode |
|---|---|---|
| Model output | HIGH / NO-GO / R06_BLOCKER | HIGH / NO-GO / R06_BLOCKER |
| Final output | HIGH / NO-GO / R06_BLOCKER | CRITICAL / NO-GO / R05_CONTRADICTION |
| Reference policy | CRITICAL / NO-GO / R05_CONTRADICTION | CRITICAL / NO-GO / R05_CONTRADICTION |
| JSON / schema | 🟢 Valid / valid | 🟢 Valid / valid |
| Model citation IDs | 🔴 Invalid | 🔴 Invalid |
| Client elapsed time | 33.563 seconds | 12.071 seconds |
| Prompt / generated tokens | 997 / 100 | 997 / 100 |
| Cached prompt tokens | 0 | 993 |
| Provider load duration | 8.760 seconds | 0.017 seconds |
| Transport / parse error | None | None |

The guarded call occurred second with a warm model and cached prompt. These timings do not establish that guarded mode is inherently faster.

## Assistant review of explanation support

The supplied structured evidence includes Linear LIN-1 = Done and GitHub GH-1 = Open, Release blocker. Both identify DEMO-RELEASE / ITEM-1 and are one hour old relative to the supplied evaluation clock.

Both model responses assert that the blocker has no matching completed Linear claim. That assertion is contradicted by the supplied LIN-1 record. Both cite `source:GH-1`, which is absent from the allowed normalized IDs `github:GH-1` and `linear:LIN-1`.

The model's NO-GO recommendation agrees with the policy, but its risk, rule and explanation do not. The guarded final result uses the deterministic baseline and cites both supplied records. The model output remains separately preserved and is not certified by that guarded verdict.

This factual-support inspection was performed by the assistant, not an independent human reviewer. The original files retain `factual_support: not_reviewed`; this later assessment does not rewrite the run.

## Interpretation limits

- Two calls on one condition do not estimate accuracy, false-ready rate, repeatability, robustness or real-world safety.
- No false-ready output occurred here; both model recommendations were NO-GO. The guard corrected severity, rule and operational explanation, not the release recommendation.
- `failed_model_calls: 0` counts execution/parsing errors, not semantic or citation correctness.
- `degraded: false` does not certify groundedness; the invalid citations and incorrect explanation are recorded separately.
- Independent labels, repeated evaluation, other source scopes and broader scenarios remain pending.
- User-reported Windows tests at 274ee22: 72 passed in 0.92 seconds. No code changed for this evidence report and those tests were not rerun for the report.

## Original artifacts

| File | SHA-256 of original uploaded bytes |
|---|---|
| [manifest.json](evidence/qwen-pilot-20261210-165006/manifest.json) | `14da24d7bcc8d5078f52c8c7e18141d57d60461866bc0218dd5be16d4060ac5a` |
| [attempts.jsonl](evidence/qwen-pilot-20261210-165006/attempts.jsonl) | `0712de14a3df55deb18b0d148046e343fce44c98ea8a113d28a14b8d4f7d588c` |
| [summary.json](evidence/qwen-pilot-20261210-165006/summary.json) | `3825a5a54c7d708ad4996f09a755b0dff303ba77d44823cec6d88a35cb7bb567` |

The extracted UTF-8 artifacts are preserved without editing their content or line endings.

## Next evidence

Run RT-001 for the remaining scopes `linear_only,github_only,empty` with the unchanged prompt/policy/model, once per model and guarded mode (six calls). Preserve this as a separate pilot directory. Combined with this run it covers four source conditions for one case, not a repeated or independent evaluation.
