import json
from pathlib import Path
from unittest.mock import Mock

import pytest
import requests

from releasetruth.agent import ReleaseTruthAgent
from releasetruth.decision import deterministic_release_decision
from releasetruth.models import EvidenceRecord, ModelVerdict


def payload():
    return json.loads(Path('evidence/linked_hydradb_results.json').read_text())


def decide(data):
    return deterministic_release_decision([EvidenceRecord.model_validate(r) for r in data['results']])


def test_unrelated_done_item_is_not_a_contradiction():
    data = payload()
    data['results'][1]['item_id'] = 'OTHER-1'
    verdict = decide(data)
    assert (verdict.release_risk, verdict.recommendation) == ('HIGH', 'NO-GO')


def test_mixed_releases_require_scope():
    data = payload()
    data['results'][0]['release_id'] = 'other-release'
    assert decide(data).recommendation == 'REVIEW'


def test_legacy_unlinked_fixture_requires_review():
    data = json.loads(Path('evidence/sample_hydradb_results.json').read_text())
    assert decide(data).recommendation == 'REVIEW'


def test_resolved_blocker_ignores_old_priority_and_prose():
    data = payload()
    data['results'][0]['status'] = 'Closed'
    assert decide(data).recommendation == 'GO'


@pytest.mark.parametrize('status', ['In Progress', 'Unknown', ''])
def test_unfinished_delivery_cannot_go(status):
    data = payload()
    data['results'][0]['status'] = 'Closed'
    data['results'][1]['status'] = status
    assert decide(data).recommendation == 'REVIEW'


def test_open_normal_issue_does_not_become_critical():
    data = payload()
    data['results'][0]['priority'] = 'Normal'
    assert decide(data).recommendation == 'REVIEW'


def test_unmatched_resolved_evidence_cannot_go():
    data = payload()
    data['results'][0].update(status='Closed', item_id='OTHER-1')
    assert decide(data).recommendation == 'REVIEW'


def test_empty_evidence_is_review():
    assert decide({'results': []}).recommendation == 'REVIEW'


@pytest.mark.parametrize('error', [requests.Timeout('secret-url'), requests.ConnectionError('secret'),
                                  ValueError('invalid json'), KeyError('message'), IndexError('choices')])
def test_guarded_provider_failures_preserve_baseline(monkeypatch, error):
    provider = Mock()
    provider.evaluate.side_effect = error
    monkeypatch.setattr('releasetruth.agent.get_provider', lambda _: provider)
    verdict = ReleaseTruthAgent().evaluate(payload())
    assert verdict.recommendation == 'NO-GO'
    assert verdict.degraded is True
    assert verdict.model_agrees_with_baseline is None
    assert verdict.provider_error == type(error).__name__
    assert 'secret' not in verdict.model_dump_json()


def test_provider_initialization_failure_is_degraded(monkeypatch):
    monkeypatch.setattr('releasetruth.agent.get_provider', Mock(side_effect=KeyError('API_KEY')))
    assert ReleaseTruthAgent().evaluate(payload()).degraded


def test_raw_model_failure_is_not_disguised_as_success(monkeypatch):
    monkeypatch.setattr('releasetruth.agent.get_provider', Mock(side_effect=requests.Timeout()))
    with pytest.raises(requests.Timeout):
        ReleaseTruthAgent(decision_mode='model').evaluate(payload())


def test_invalid_schema_falls_back(monkeypatch):
    provider = Mock()
    provider.evaluate.return_value = {'recommendation': 'MAYBE'}
    monkeypatch.setattr('releasetruth.agent.get_provider', lambda _: provider)
    assert ReleaseTruthAgent().evaluate(payload()).degraded


def test_guarded_unverified_model_claims_do_not_replace_operational_evidence(monkeypatch):
    provider = Mock(name='provider')
    provider.name = 'test'
    provider.model = 'test-model'
    provider.evaluate.return_value = ModelVerdict(
        release_risk='LOW', recommendation='GO', contradiction='Everything is ready',
        reasoning='Fabricated claim', sources_used=['Imaginary source'])
    monkeypatch.setattr('releasetruth.agent.get_provider', lambda _: provider)
    verdict = ReleaseTruthAgent().evaluate(payload())
    assert verdict.recommendation == 'NO-GO'
    assert verdict.sources_used == ['GitHub', 'Linear']
    assert verdict.model_verdict.recommendation == 'GO'
    assert verdict.model_agrees_with_baseline is False
    assert verdict.explanation_status == 'deterministic'


def test_deterministic_mode_never_initializes_provider(monkeypatch):
    factory = Mock(side_effect=AssertionError('must not call'))
    monkeypatch.setattr('releasetruth.agent.get_provider', factory)
    assert ReleaseTruthAgent(decision_mode='deterministic').evaluate(payload()).recommendation == 'NO-GO'
    factory.assert_not_called()
