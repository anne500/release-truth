# 🛡️ Citation publication boundary v1

[Project home](../../README.md) · [Frozen pilot](BOUNDED_PILOT_SUBMISSION_20261210.md)

🟢 Opt-in research extension: Windows tests, offline replay and targeted live verification reported on December 11, 2026. Raw new-run artifact ingestion pending. The original runner, dataset, policy, prompt and archived responses remain unchanged.

## 🔬 Method

The new publication view retains the deterministic policy verdict and exposes model reasoning only when its source-record identifiers pass membership, nonempty (if records exist), and duplicate checks. Invalid responses are preserved in the original journal. Model failure yields an unavailable explanation. Citation validity does not establish relevance, claim support, freshness or adequate coverage; empty evidence with empty citations can still produce unsupported reasoning. No semantic grounding or real-world safety claim is made.

## ▶ Verification

From the repository root with the existing virtual environment:

```powershell
python -m pytest -q
$stamp = Get-Date -Format yyyyMMdd-HHmmss
python scripts/run_citation_boundary_v1.py --output "results/citation-replay-$stamp.json"
python scripts/run_citation_boundary_v1.py --live --output "results/citation-live-$stamp"
```

The replay reads all twelve archived responses, with zero inference calls. Observed in the Windows transcript: ten abstentions and two structurally passing empty-citation responses. Live mode runs two actual Qwen calls on RT-001 with a separately recorded prompt amendment; the raw journal and publication view are separate. These are development experiments, not independent accuracy estimates.

## 👤 Researcher review

The researcher completed twelve assessments in Chat on December 10–11: 96/116 applicable points (82.8%), excluding two N/A ratings. Criterion totals: factual support 18/24, evidence interpretation 22/22, citation correctness 16/22, policy consistency 22/24, missing evidence 18/24. This is a descriptive non-blinded researcher assessment; the private individual ratings remain outside this public branch to avoid contaminating independent review. No second reviewer or adjudicated human labels yet. Human citation ratings differ from the automated ID check, and missing evidence was sometimes interpreted as NO-GO rather than REVIEW (both are release holds). Preserve this disagreement; do not overwrite ratings.

## 🎨 Output boundary

- 🟢 Pass: structural checks only, not factual certification.
- 🔴 Abstain: explanation omitted, original retained.
- ⚪ Unavailable: no parsed model response.
- 🛡️ Policy verdict: unchanged in the separate publication view.

## 📊 December 11 verification results

Source: user-supplied Windows PowerShell transcript at code checkpoint `bf97553`; GitHub Actions run [48827225914](https://github.com/anne500/release-truth/actions/runs/48827225914) succeeded for that commit. New run files have not yet been ingested or independently hash-verified.

| Check | Result |
|---|---|
| Engineering tests | 🟢 82 passed in 0.89 s |
| Archived replay | 12 responses: 2 pass, 10 abstain, 0 unavailable; zero inference calls |
| Targeted live calls | 2 attempted, 0 failed, 2 structural passes |
| Matched RT-001 full-evidence original citation validity | 0/2 |
| Matched RT-001 full-evidence amended-prompt citation validity | 2/2 |
| Published deterministic verdict | 2/2 CRITICAL / NO-GO / R05_CONTRADICTION |
| Semantic support | 🟡 Both displayed explanations contain a matching-item contradiction; assistant inspection only |

Both new explanations state that no matching completed Linear claim exists despite acknowledging LIN-1. The structured records have matching release and item identifiers and fresh Done/Open-blocker states. The citation check passes but the claim is inconsistent with the bundle. Do not present these explanations as verified or use them as decision authority. The two empty-evidence archived passes likewise do not certify semantic support.

The observed improvement is descriptive, on one selected synthetic condition with two calls per checkpoint. The publication view retains the baseline by construction; this is not measured improvement in raw verdict accuracy. No generalization or causal claim is supported.

### Reported provenance

Run: `citation-live-20261211-084639`.

- Manifest SHA-256: `aa039d6022c518c6370d95b9e965115b9398a6df08fe0215d02279534660b6f7`
- Journal SHA-256: `462ad1882c0cd88e0368d71513e6c55e340903a07495caa8ea67ea0941455c5d`
- Boundary SHA-256: `f67876782da7566bc4c4fb71b9faae4e8bae5914e0b46878b1d03e3396a34114`

These hashes are transcribed from the publication output, not independently recomputed. Preserve the complete original run directory and replay report before final evidence publication.

### 🎓 Final Update wording

A separately versioned citation publication boundary withheld ten of twelve archived model explanations, all with invalid citation IDs. Two additional live Qwen calls on the same full-evidence contradiction condition passed structural citation validation after a prompt amendment, compared with zero of two original calls. Both new explanations still misinterpreted the matching completed delivery record, while the publication view retained the deterministic CRITICAL / NO-GO verdict. This distinguishes structural citation validity from semantic grounding and motivates further independent review and claim-level verification.
