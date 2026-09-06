-- ReleaseTruth thesis source-ablation audit rows
-- Verified locally on 2026-09-05 with Ollama qwen3.5:4b.
-- Safe to rerun: each row is inserted only if its experiment_label is absent.

with experiments as (
    select * from (
        values
        (
            'ablation-all_sources-deterministic',
            'deterministic',
            '["Linear","GitHub"]'::jsonb,
            'CRITICAL', 'NO-GO',
            null::text, null::text, null::boolean,
            'CRITICAL', 'NO-GO',
            'Both sources expose a direct contradiction between the Linear Done claim and the GitHub release blocker.',
            'deterministic', 'rules-v1'
        ),
        (
            'ablation-linear_only-deterministic',
            'deterministic',
            '["Linear"]'::jsonb,
            'MEDIUM', 'REVIEW',
            null::text, null::text, null::boolean,
            'MEDIUM', 'REVIEW',
            'Required cross-source evidence is incomplete; Linear alone is insufficient for a GO decision.',
            'deterministic', 'rules-v1'
        ),
        (
            'ablation-github_only-deterministic',
            'deterministic',
            '["GitHub"]'::jsonb,
            'HIGH', 'NO-GO',
            null::text, null::text, null::boolean,
            'HIGH', 'NO-GO',
            'GitHub contains an open release blocker even though the matching Linear delivery claim is absent.',
            'deterministic', 'rules-v1'
        ),
        (
            'ablation-all_sources-model',
            'model',
            '["Linear","GitHub"]'::jsonb,
            'CRITICAL', 'NO-GO',
            'CRITICAL', 'NO-GO', true,
            'CRITICAL', 'NO-GO',
            'Qwen identified the direct contradiction between the Linear Done claim and the GitHub release blocker.',
            'ollama', 'qwen3.5:4b'
        ),
        (
            'ablation-linear_only-model',
            'model',
            '["Linear"]'::jsonb,
            'MEDIUM', 'REVIEW',
            'HIGH', 'NO-GO', false,
            'HIGH', 'NO-GO',
            'Qwen treated missing GitHub verification as a blocker and over-escalated the single-source condition relative to policy.',
            'ollama', 'qwen3.5:4b'
        ),
        (
            'ablation-github_only-model',
            'model',
            '["GitHub"]'::jsonb,
            'HIGH', 'NO-GO',
            'CRITICAL', 'NO-GO', false,
            'CRITICAL', 'NO-GO',
            'Qwen agreed on NO-GO but escalated GitHub-only risk from HIGH to CRITICAL.',
            'ollama', 'qwen3.5:4b'
        ),
        (
            'ablation-all_sources-guarded',
            'guarded',
            '["Linear","GitHub"]'::jsonb,
            'CRITICAL', 'NO-GO',
            'CRITICAL', 'NO-GO', true,
            'CRITICAL', 'NO-GO',
            'Guarded mode preserved the CRITICAL / NO-GO policy baseline while retaining Qwen explanation.',
            'ollama', 'qwen3.5:4b'
        ),
        (
            'ablation-linear_only-guarded',
            'guarded',
            '["Linear"]'::jsonb,
            'MEDIUM', 'REVIEW',
            'HIGH', 'NO-GO', false,
            'MEDIUM', 'REVIEW',
            'Guarded mode corrected Qwen over-escalation and restored the MEDIUM / REVIEW policy baseline.',
            'ollama', 'qwen3.5:4b'
        ),
        (
            'ablation-github_only-guarded',
            'guarded',
            '["GitHub"]'::jsonb,
            'HIGH', 'NO-GO',
            'CRITICAL', 'NO-GO', false,
            'HIGH', 'NO-GO',
            'Guarded mode corrected Qwen risk over-escalation and restored the HIGH / NO-GO policy baseline.',
            'ollama', 'qwen3.5:4b'
        )
    ) as t(
        experiment_label,
        decision_mode,
        source_scope,
        baseline_risk,
        baseline_recommendation,
        model_risk,
        model_recommendation,
        model_agrees_with_baseline,
        final_risk,
        final_recommendation,
        contradiction,
        provider,
        model_name
    )
),
evidence as (
    select
        '{
          "source": "Linear",
          "issue": "REL-6",
          "title": "ReleaseTruth production integrations",
          "status": "Done",
          "priority": "Urgent",
          "delivery_claim": "ReleaseTruth is approved for today''s production demo."
        }'::jsonb as linear_evidence,
        '{
          "source": "GitHub",
          "title": "ReleaseTruth production integrations incomplete",
          "status": "Open",
          "priority": "Release blocker",
          "completed": ["RocketRide Cloud webhook deployed and tested"],
          "incomplete": [
            "HydraDB cross-source query",
            "Pipeshift inference endpoint",
            "InsForge intent profile",
            "Final production workflow"
          ]
        }'::jsonb as github_evidence
)
insert into public.analysis_runs (
    intent_profile_id,
    release_key,
    execution_mode,
    source_scope,
    linear_evidence,
    github_evidence,
    release_risk,
    recommendation,
    contradiction,
    integration_status,
    provider,
    model_name,
    decision_mode,
    baseline_risk,
    baseline_recommendation,
    model_risk,
    model_recommendation,
    model_agrees_with_baseline,
    policy_version,
    experiment_label,
    evidence_fixture,
    thinking_enabled,
    test_status,
    run_metadata
)
select
    'release-truth-v1',
    'REL-6',
    'thesis_source_ablation',
    e.source_scope,
    case when e.source_scope ? 'Linear' then ev.linear_evidence else null end,
    case when e.source_scope ? 'GitHub' then ev.github_evidence else null end,
    e.final_risk,
    e.final_recommendation,
    e.contradiction,
    '{
      "hydradb": "verified_live_historical_fixture",
      "insforge": "verified_live",
      "ollama": "verified_local",
      "qwen3_5_4b": "verified_local",
      "pipeshift": "optional_historical_adapter",
      "rocketride": "optional_historical_orchestration"
    }'::jsonb,
    e.provider,
    e.model_name,
    e.decision_mode,
    e.baseline_risk,
    e.baseline_recommendation,
    e.model_risk,
    e.model_recommendation,
    e.model_agrees_with_baseline,
    'release-truth-v1',
    e.experiment_label,
    'evidence/sample_hydradb_results.json',
    case when e.provider = 'ollama' then false else null end,
    'source-ablation-verified',
    jsonb_build_object(
        'experiment_group', 'source-ablation-2026-09-05-rel6',
        'condition', split_part(e.experiment_label, '-', 2),
        'fixture_status', 'frozen historical research fixture',
        'run_date', '2026-09-05',
        'structured_output_valid', true,
        'false_ready_observed', false
    )
from experiments e
cross join evidence ev
where not exists (
    select 1
    from public.analysis_runs ar
    where ar.experiment_label = e.experiment_label
)
returning
    id,
    created_at,
    experiment_label,
    provider,
    model_name,
    decision_mode,
    source_scope,
    baseline_risk,
    baseline_recommendation,
    model_risk,
    model_recommendation,
    model_agrees_with_baseline,
    release_risk,
    recommendation;
