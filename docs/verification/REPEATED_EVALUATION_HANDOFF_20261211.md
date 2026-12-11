# 🔬 ReleaseTruth final-report audit and repeated-evaluation handoff

**Evidence cutoff:** December 11, 2026 (Pacific). Source checkpoint [f5dc800](https://github.com/anne500/release-truth/commit/f5dc800082c528103ccbf06d7d37774041acb612). The frozen candidate and original journals are unchanged. This is a development audit, not independent evaluation.

## 👤 Human review

- Policy assumptions approved; RT-002 four scopes reviewed with AI assistance, not independent.
- Original explanation researcher ratings: 12/12, 96/116 applicable points (82.8%), non-blinded. Two N/A ratings excluded; individual ratings private. Do not show prior assessments or this report to the independent reviewer.
- Review packet verified: 30 cases, four scopes, 120 unique conditions; all case inputs match the frozen dataset inputs; frozen rating CSV has 120 rows, zero filled.
- Independent scenario/scope ratings: 120 per reviewer outstanding. Use the existing label-free inputs, policy and blank CSV, not the draft labels/conformance or prior judgments. Keep original independent ratings before adjudication; resolve ambiguities and version any changed dataset/policy/labels. No human-validated labels yet.
- Independent factual support: 12 original explanations and two new citation-boundary explanations remain to review. The two new explanations also lack researcher ratings. Keep original and amended-prompt results separate. Compare reviewers only after both sheets are locked; do not overwrite disagreements.
- Full repeated output grounding: predeclare a human-rating sample or all outputs and rubric before analysis. A sample does not certify unreviewed outputs.

## 📊 Recomputed archive results

Read the four committed manifests and journals directly. Each of the 14 planned calls has exactly one started and completed event; 14/14 parsed model objects agree with the JSON in their saved raw provider responses. All 14 are schema-valid, zero recorded execution failures. This inspection did not invoke a model or modify original artifacts.

Original prompt, six conditions, distinct calls for each mode:

| Metric | Model-only (6) | Underlying model in guarded calls (6) | Guarded final (6) |
|---|---:|---:|---:|
| Recommendation agreement vs deterministic reference | 4/6 | 4/6 | 6/6 by construction |
| Exact risk + recommendation agreement | 2/6 | 2/6 | 6/6 by construction |
| Exact risk + recommendation + rule | 2/6 | 2/6 | 6/6 by construction |
| Contradiction TP / FP / FN | 0 / 0 / 2 | 0 / 0 / 2 | 2 / 0 / 0 |
| Contradiction precision | null (0/0) | null (0/0) | 2/2 |
| Contradiction recall | 0/2 | 0/2 | 2/2 |
| Contradiction F1 | 0 | 0 | 1 by construction |
| False-ready | 0/5 | 0/5 | 0/5 |
| False-block | 0/1 | 0/1 | 0/1 |
| Unnecessary review | 0/1 | 0/1 | 0/1 |
| Schema success of underlying model | 6/6 | 6/6 | same guarded calls, not additional inference |
| Invalid citation IDs in underlying model | 5/6 | 5/6 | same guarded calls |

No false-ready reduction demonstrated. Two raw REVIEW conditions over-escalated to NO-GO. These counts use a policy reference, not independently reviewed labels; the six selected conditions are correlated development observations. No repeated-call estimate.

Separate amended-prompt experiment: model-only 1/1 recommendation agreement, 0/1 exact risk/recommendation/rule; underlying guarded model same; guarded final 1/1 by construction. Both new calls structurally cite valid IDs but misinterpret matching Linear Done evidence. No semantic correctness claim. The archived replay withheld ten invalid-citation outputs; two empty-evidence passes are not evidence of factual support. Do not pool the 12 original and two amended calls into one accuracy estimate.

Sources: [original pilot](BOUNDED_PILOT_SUBMISSION_20261210.md), [citation-boundary report](CITATION_BOUNDARY_V1.md), [frozen protocol](../../evaluation/PROTOCOL_V1.md).

## 🧪 Full repeated experiment

30 scenarios × 4 scopes × 3 repeats × 2 actual call modes = **720 new calls per provider** (360 model-only and 360 guarded). Zero full-protocol repeated calls performed. Pilot and amended-prompt calls do not count toward the 720. The 120 draft conditions contain 10 GO, 22 NO-GO, 88 REVIEW; these counts are not reviewed labels. Do not disclose them to the independent reviewer.

A separate runner is prepared for offline planning and gated execution; the frozen original pilot and prompt are not changed. Its default path builds 720 distinct request/attempt identities, with paired modes alternating order deterministically to avoid all raw calls preceding their guarded counterparts. This is an implementation decision not specified by the frozen protocol. Freeze it before collecting full results. It validates frozen file hashes, requires all 120 locked reference labels and an explicit operator attestation of independent review, refuses changed labels until adjudicated/versioned, and never inserts review labels into requests. This gate checks completeness and consistency, not human independence. New runs require a clean checkout, a new output directory and a resolved Ollama model digest. No automatic retry/resume: a started event without completion remains visible. HTTP body bytes (including non-JSON/HTTP failures when available), error classes, parsed output, deterministic baseline and final mode decision are recorded separately. Keep private labels outside public Git commits. An endpoint preflight failure records zero inference calls.

### ▶ Offline first

```powershell
python scripts/run_repeated_research_v1.py
```

Expected: 720 planned, 0 executed. **Do not execute today before independent labels are locked and ambiguities resolved.** Use the command below only when that prerequisite is actually met and the code CI is green.

```powershell
$run = "results/repeated-v1-" + (Get-Date -Format "yyyyMMdd-HHmmss")
python scripts/run_repeated_research_v1.py --execute --attest-independent-review --reviewed-labels results/reviewed-labels-private.csv --output $run
```

The runner records descriptive metrics with explicit denominators and three-repetition agreement. It does not complete scenario-clustered inference, H1 full-to-scoped contradiction loss analysis, human grounding review, held-out validation or hosted-provider H3. These require separate analysis of the preserved output. A full hosted-provider comparison requires a separately versioned adapter and 720 corresponding calls; no H3 result is claimed. The review gate requires the frozen scoped rule labels to be accepted; preserve any dissent and version/adjudicate instead of forcing agreement.

## 🎓 Final Report handoff

Report 97 engineering tests passed in 1.15 s in [PR #11 CI](https://github.com/anne500/release-truth/actions/runs/48853902570) at eae8b91 (82 earlier citation-boundary tests + nine real-evidence interface tests + six repeated-runner tests), 120/120 offline draft-label conformance, original 12-call pilot, 2/6 exact raw-model agreement versus 6/6 guarded agreement by construction, 10/12 invalid-ID outputs, ten replay abstentions, and separate 2/2 structural passes with semantic errors persisting. Report 96/116 non-blinded researcher points. State independent labels, explanation review, full repeated evaluation and hosted comparison are pending. A green gate is not independent correctness or production safety. No new live inference is needed for today's bounded report.

### Verified implementation checkpoint

[PR #11](https://github.com/anne500/release-truth/pull/11) merged at [78f970e](https://github.com/anne500/release-truth/commit/78f970e999bf139b23d118e4f390b4e0b73df305) after successful CI. The dry run planned 720 calls, 360 per mode, and executed zero. Live execution has not been tested against Ollama. [Real Home Assistant evidence interface](HOME_ASSISTANT_EVIDENCE_INTERFACE_V1.md) separately verified two offline CI snapshots, both REVIEW for missing Linear evidence. Independent review and full repeated evaluation remain pending.

### Windows local acceptance (December 11, 2026)

Source: user-supplied PowerShell transcript from the active virtual environment at clean checkout [9f32484](https://github.com/anne500/release-truth/commit/9f32484d24904bd447828f01727a8e6c022af1ae). This records observed local results, not an additional assistant-executed test.

| Command | Observed result |
|---|---|
| `python -m pytest -q` | 97 passed in 1.57 s |
| `python scripts/evaluate_research.py` | 120/120 draft-label conformance; 0 failed; 0 model calls |
| `python scripts/run_repeated_research_v1.py` | 720 planned; 0 executed; 120 conditions; 3 repetitions; 360 calls per mode; independent review required |

The local conformance output reported the frozen dataset, policy and implementation SHA-256 hashes matching the recorded values in [the candidate manifest](../../evaluation/manifest-v1.json). Local and hosted CI results agree on passing engineering-test counts and planning scope. This is offline verification only. No new live inference, human ratings or independent accuracy results were produced. No further local rerun is needed for this documentation-only recording.
