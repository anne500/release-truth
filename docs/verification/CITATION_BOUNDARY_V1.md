# 🛡️ Citation publication boundary v1

[Project home](../../README.md) · [Frozen pilot](BOUNDED_PILOT_SUBMISSION_20261210.md)

🟡 Opt-in research extension. Verification pending. The original runner, dataset, policy, prompt and archived responses remain unchanged.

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

The replay reads all twelve archived responses, with zero inference calls. Expected (not yet measured): ten abstentions and two structurally passing empty-citation responses. Live mode runs two actual Qwen calls on RT-001 with a separately recorded prompt amendment; the raw journal and publication view are separate. These are development experiments, not independent accuracy estimates.

## 👤 Researcher review

The researcher completed twelve assessments in Chat on December 10–11: 96/116 applicable points (82.8%), excluding two N/A ratings. Criterion totals: factual support 18/24, evidence interpretation 22/22, citation correctness 16/22, policy consistency 22/24, missing evidence 18/24. This is a descriptive non-blinded researcher assessment; the private individual ratings remain outside this public branch to avoid contaminating independent review. No second reviewer or adjudicated human labels yet. Human citation ratings differ from the automated ID check, and missing evidence was sometimes interpreted as NO-GO rather than REVIEW (both are release holds). Preserve this disagreement; do not overwrite ratings.

## 🎨 Output boundary

- 🟢 Pass: structural checks only, not factual certification.
- 🔴 Abstain: explanation omitted, original retained.
- ⚪ Unavailable: no parsed model response.
- 🛡️ Policy verdict: unchanged in the separate publication view.
