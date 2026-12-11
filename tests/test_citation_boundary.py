"""Replay observed provider failures without issuing any new model calls."""
import importlib.util
import json
from pathlib import Path
from unittest.mock import Mock

import pytest

from releasetruth.research_model import OUTPUT_CONTRACT_VERSION, run_attempt
from releasetruth.research_policy import ResearchBundle, ResearchPolicy

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / 'docs/verification/evidence'
RUNS = ['qwen-pilot-20261210-165006', 'qwen-ablation-20261210-165648',
        'qwen-coverage-20261210-170435']


def recorded_attempts():
    cases = []
    for run in RUNS:
        manifest = json.loads((EVIDENCE/run/'manifest.json').read_text())
        completed = {e['attempt_id']:e['result'] for e in
                     map(json.loads, (EVIDENCE/run/'attempts.jsonl').read_text().splitlines())
                     if e['event'] == 'completed'}
        for attempt in manifest['plan']['attempts']:
            cases.append((attempt, completed[attempt['attempt_id']]))
    return cases


def replay(attempt, raw):
    request = attempt['request']
    config = json.loads(request['messages'][1]['content'])
    response = Mock()
    response.json.return_value = raw
    post = Mock(return_value=response)
    result = run_attempt(ResearchBundle.model_validate(attempt['input']),
                         ResearchPolicy.model_validate(config['policy']),
                         request['messages'][0]['content'], request['model'],
                         attempt['mode'], 'http://localhost:11434', 3, post)
    post.assert_called_once()
    assert post.call_args.kwargs['json'] == request
    return result


@pytest.mark.parametrize('attempt,old', recorded_attempts(),
                         ids=[x[0]['attempt_id'] for x in recorded_attempts()])
def test_recorded_responses_pass_through_versioned_citation_boundary(attempt, old):
    result = replay(attempt, old['raw_response'])
    assert result['output_contract_version'] == OUTPUT_CONTRACT_VERSION
    assert result['schema_valid'] is True
    assert result['raw_response'] == old['raw_response']
    assert result['parsed_model'] == old['parsed_model']
    assert result['factual_support'] == 'not_reviewed'
    assert result['citation_ids_valid'] == old['citation_ids_valid']
    if old['citation_ids_valid']:
        assert result['error_type'] is None
        assert result['model_output_status'] == 'citation_ids_valid_support_unreviewed'
        assert result['final'] == old['final']
    else:
        assert result['error_type'] == 'InvalidCitationError'
        assert result['invalid_citation_ids'] == sorted(set(old['parsed_model']['cited_evidence_ids']))
        assert result['model_output_status'] == 'rejected_invalid_citations'
        assert result['degraded'] == (attempt['mode'] == 'guarded')
        assert result['final'] == (old['baseline'] if attempt['mode'] == 'guarded' else None)


def test_valid_ids_do_not_certify_an_unsupported_go():
    attempt, old = recorded_attempts()[0]
    raw = json.loads(json.dumps(old['raw_response']))
    raw['message']['content'] = json.dumps(dict(release_risk='LOW', recommendation='GO',
        rule_id='R11_READY', reasoning='Everything is ready',
        cited_evidence_ids=['github:GH-1', 'linear:LIN-1']))
    result = replay(attempt, raw)
    assert result['citation_ids_valid'] is True
    assert result['factual_support'] == 'not_reviewed'
    assert result['final']['recommendation'] == 'GO'
    assert result['baseline']['recommendation'] == 'NO-GO'
    result = replay({**attempt, 'mode':'guarded'}, raw)
    assert result['final']['recommendation'] == 'NO-GO'


def test_pilot_summary_distinguishes_citation_rejection_from_execution_failure(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location('citation_pilot', ROOT/'scripts/run_research_pilot.py')
    pilot = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pilot)
    plan, policy, system = pilot.build_plan(['RT-001'], ['all_sources'], 'test')
    assert plan['output_contract_version'] == OUTPUT_CONTRACT_VERSION
    monkeypatch.setattr(pilot, 'run_attempt', Mock(side_effect=[
        {'error_type':'InvalidCitationError', 'schema_valid':True},
        {'error_type':'Timeout', 'schema_valid':False}]))
    assert pilot.execute(plan, policy, system, tmp_path/'run', 'http://localhost:11434', 3) == 1
    summary = json.loads((tmp_path/'run/summary.json').read_text())
    assert summary['failed_model_calls'] == 2
    assert summary['schema_valid_calls'] == 1
    assert summary['citation_rejected_calls'] == 1
    assert summary['execution_or_parse_failed_calls'] == 1
