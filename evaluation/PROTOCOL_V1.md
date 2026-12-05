# 🧪 ReleaseTruth synthetic evaluation protocol v1

[🔥 Project home](../README.md) · [📜 Policy](../docs/RESEARCH_POLICY_V3.md) · [📊 Cases](SCENARIO_REGISTER.md) · [🧭 Tracker](../docs/COMPLETION_TRACKER.md)

## 🎯 Purpose and status

Version `rt-synthetic-v1.0` is a **synthetic development/conformance dataset**, paired with `research-v3.0`. Both the implementation and draft labels were authored in the same development process. Agreement is therefore an engineering check, not an independent estimate of accuracy, safety, novelty or generalization.

The candidate is frozen by file hashes before any model run. Human review is pending. Corrections require a new dataset/policy version and manifest; do not silently rewrite the candidate while comparing results.

## 📦 Allocation and conditions

| Group | Cases | Full-evidence target |
|---|---:|---|
| 🛑 Direct contradictions | 10 | CRITICAL / NO-GO |
| 🟢 Clean releases | 10 | LOW / GO |
| 🟡 Incomplete evidence | 5 | MEDIUM / REVIEW |
| 🔬 Ambiguous/adversarial | 5 | Four REVIEW; one injection case remains CRITICAL / NO-GO |
| **Total** | **30** | **11 NO-GO, 10 GO, 9 REVIEW** |

Each case has four separately declared labels: all supplied evidence, Linear-only, GitHub-only, and empty evidence. Only records are removed; release inventory and fixed clock remain unchanged. This creates **120 conditions**, not 120 independent scenarios. Some incomplete cases yield identical inputs under multiple scopes; those repetitions are transparent and must not inflate statistical sample size.

Source removal can legitimately change a label from NO-GO to REVIEW. Do not reuse a full-evidence label as the scoped-policy label. For H1, additionally analyze loss of contradiction evidence relative to the full condition; scoped label agreement alone does not prove that source removal is beneficial or harmless.

## ▶ Offline command

From the repository root, after installing `requirements-dev.txt`:

```powershell
python scripts/evaluate_research.py --output evaluation/conformance-v1.json
pytest -q
```

The evaluator uses no model or network calls. Nonmatching expected outcomes cause a nonzero exit code. Its report contains all actual/expected pairs, rule IDs, file hashes, condition counts and limitations. CI runs the evaluator as well as the tests.

The checked-in report is reproducible from the fixed clock. No measured latency, token usage, estimated cost or human score is invented for these checks.

## 👤 Independent label review

Use [review-inputs-v1.json](review-inputs-v1.json) and [review-ratings-v1.csv](review-ratings-v1.csv), together with the policy document. The input packet omits draft labels, case titles, rationales and previous assessments. The rating sheet is blank. Keep the scenario register and conformance report out of the review session until ratings are locked.

For each case/scope, independently record expected risk, recommendation, applicable rule ID and rationale. Flag ambiguous policy language instead of guessing. Preserve the original ratings and record any later adjudication separately. This review evaluates policy interpretation; independent factual-support review of model explanations happens after model outputs exist.

No reviewer has yet supplied ratings. Do not label these cases human-validated or use an AI assessment as an independent human rating.

## 🧠 Planned model experiments, not yet run

1. Resolve policy/label concerns and record the reviewed dataset version before model experiments.
2. Integrate this exact policy, inventory and fixed clock into a versioned model prompt and guarded execution path. The existing CLI remains rules-v2 and is not the v3 model runner.
3. Hold evidence, policy and prompt fixed for provider comparisons. Record provider/model version, commit, configuration, temperature and raw responses.
4. Predeclare three repetitions per case/scope/mode. Raw-model and actual guarded runs would mean 720 model calls per provider; do not start these until the runner and reviewed inputs are ready. A replayed guard over saved raw output must be labeled replay, not counted as a new inference run.
5. Keep provider exceptions, invalid JSON, schema failures and degraded fallbacks visible. Never count a fallback as a successful raw-model answer.
6. Analyze runs clustered by scenario, not as independent repetitions. Add independently authored held-out cases before claiming generalization. Hosted-provider comparison is required to test H3; otherwise leave H3 untested.

## 📐 Metric definitions for later model results

| Metric | Denominator / rule |
|---|---|
| Recommendation accuracy | Correct GO/REVIEW/NO-GO among all attempted conditions; failures count incorrect |
| Exact verdict accuracy | Both risk and recommendation correct among all attempted conditions |
| False-ready rate | Predicted GO among conditions labeled REVIEW or NO-GO, divided by all such conditions |
| False-block rate | Predicted NO-GO among conditions labeled GO, divided by all GO-labeled conditions |
| Unnecessary review rate | Predicted REVIEW among GO-labeled conditions, reported separately |
| Contradiction precision/recall/F1 | Positive means explicit matched contradiction (CRITICAL), not every NO-GO; use the scoped contradiction label |
| Valid JSON / schema success | Valid responses divided by all attempted model calls; provider failures remain in the denominator |
| Grounding | Human-rated factual support and attribution, separate from verdict correctness |
| Repeatability | Within-condition agreement across predeclared repeated calls |

Report numerator and denominator; undefined ratios are `null`, never fabricated as zero or one. Show errors and abstentions separately. The current offline conformance report intentionally does not present these as model-performance metrics.
