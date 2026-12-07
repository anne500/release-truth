from copy import deepcopy
import importlib.util
import json
from pathlib import Path
from unittest.mock import Mock

import pytest
import requests

from releasetruth.research_model import run_attempt
from releasetruth.research_policy import ResearchBundle

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('pilot',ROOT/'scripts/run_research_pilot.py')
pilot=importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


def config():
    return pilot.build_plan(['RT-001'],['all_sources'],'test-model')


def response(content):
    r=Mock()
    r.json.return_value={'model':'test-model','message':{'content':content},'prompt_eval_count':10,'eval_count':20}
    return r


def raw_go():
    return dict(release_risk='LOW',recommendation='GO',rule_id='R11_READY',
                reasoning='Unsupported clean claim',cited_evidence_ids=['github:FAKE'])


def test_prompt_has_context_without_labels():
    plan,policy,system=config()
    assert len(plan['attempts'])==2
    request=plan['attempts'][0]['request']
    user=json.loads(request['messages'][1]['content'])
    assert set(user)=={'policy','bundle'}
    assert user['bundle']['expected_item_ids']==['ITEM-1']
    assert user['bundle']['as_of']
    assert 'expected_recommendation' not in json.dumps(request)
    assert user['policy']['max_age_seconds']==86400


def test_actual_guarded_attempt_keeps_baseline_and_records_raw_disagreement():
    plan,policy,system=config()
    post=Mock(return_value=response(json.dumps(raw_go())))
    result=run_attempt(ResearchBundle.model_validate(plan['attempts'][0]['input']),policy,system,'test','guarded','http://localhost:11434',3,post)
    post.assert_called_once()
    assert result['final']['recommendation']=='NO-GO'
    assert result['parsed_model']['recommendation']=='GO'
    assert result['citation_ids_valid'] is False
    assert result['raw_response'] is not None
    assert result['factual_support']=='not_reviewed'


@pytest.mark.parametrize('mode',['model','guarded'])
@pytest.mark.parametrize('kind',['timeout','json','schema','shape'])
def test_failures_never_become_successful_model_answers(mode,kind):
    plan,policy,system=config()
    post=Mock(side_effect=requests.Timeout('secret url')) if kind=='timeout' else Mock(return_value=response(
        'not json' if kind=='json' else '{}' if kind=='schema' else '[]'))
    result=run_attempt(ResearchBundle.model_validate(plan['attempts'][0]['input']),policy,system,'test',mode,'http://localhost:11434',3,post)
    assert result['error_type'] is not None
    assert result['schema_valid'] is False
    assert result['parsed_model'] is None
    assert result['degraded']==(mode=='guarded')
    assert (result['final'] is None)==(mode=='model')
    assert 'secret url' not in json.dumps(result)


def test_plan_filters_scope_without_changing_clock_inventory():
    plan,_,_=pilot.build_plan(['RT-001'],['empty'],'test')
    assert plan['attempts'][0]['input']['results']==[]
    assert plan['attempts'][0]['input']['expected_item_ids']==['ITEM-1']


@pytest.mark.parametrize('cases,scopes',[(['RT-999'],['all_sources']),(['RT-001']*2,['all_sources']),
    (['RT-001','RT-002','RT-003','RT-004'],['all_sources']),(['RT-001'],['bad'])])
def test_plan_rejects_invalid_or_unbounded_requests(cases,scopes):
    with pytest.raises(ValueError):pilot.build_plan(cases,scopes,'test')


def test_journal_has_two_distinct_model_attempts_and_refuses_overwrite(tmp_path,monkeypatch):
    plan,policy,system=config()
    call=Mock(return_value={'error_type':None})
    monkeypatch.setattr(pilot,'run_attempt',call)
    folder=tmp_path/'pilot'
    assert pilot.execute(plan,policy,system,folder,'http://localhost:11434',3)==0
    assert call.call_count==2
    events=[json.loads(x) for x in (folder/'attempts.jsonl').read_text().splitlines()]
    assert [e['event'] for e in events]==['started','completed','started','completed']
    before=(folder/'attempts.jsonl').read_bytes()
    with pytest.raises(FileExistsError):pilot.execute(plan,policy,system,folder,'http://localhost:11434',3)
    assert (folder/'attempts.jsonl').read_bytes()==before
    assert call.call_count==2


def test_interrupted_attempt_remains_visible(tmp_path,monkeypatch):
    plan,policy,system=config()
    monkeypatch.setattr(pilot,'run_attempt',Mock(side_effect=KeyboardInterrupt))
    with pytest.raises(KeyboardInterrupt):pilot.execute(plan,policy,system,tmp_path/'run','http://localhost:11434',3)
    events=(tmp_path/'run/attempts.jsonl').read_text().splitlines()
    assert len(events)==1 and json.loads(events[0])['event']=='started'
    assert not (tmp_path/'run/summary.json').exists()
