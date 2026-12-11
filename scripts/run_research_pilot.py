#!/usr/bin/env python3
"""Plan or execute a small engineering pilot. Not the final research evaluation."""
from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from releasetruth.research_policy import ResearchBundle, ResearchPolicy
from releasetruth.research_model import OUTPUT_CONTRACT_VERSION, request_body, run_attempt


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def append_event(handle, event):
    handle.write(json.dumps(event, sort_keys=True)+'\n')
    handle.flush()
    os.fsync(handle.fileno())


def build_plan(cases, scopes, model):
    dataset_path = ROOT / 'evaluation/scenarios-v1.json'
    policy_path = ROOT / 'policies/research-v3.json'
    prompt_path = ROOT / 'evaluation/prompts/research-v3-system-v1.txt'
    dataset = json.loads(dataset_path.read_text(encoding='utf-8'))
    policy = ResearchPolicy.model_validate_json(policy_path.read_text(encoding='utf-8'))
    if dataset['policy_version'] != policy.policy_version:
        raise ValueError('Dataset/policy version mismatch')
    index = {c['scenario_id']:c for c in dataset['scenarios']}
    if not 1 <= len(cases) <= 3 or len(set(cases)) != len(cases) or any(c not in index for c in cases):
        raise ValueError('Pilot requires 1 to 3 unique existing case IDs')
    allowed = {'all_sources':None, 'linear_only':'linear', 'github_only':'github', 'empty':''}
    if not scopes or len(scopes) != len(set(scopes)) or any(s not in allowed for s in scopes):
        raise ValueError('Invalid or duplicate source scopes')
    system = prompt_path.read_text(encoding='utf-8')
    attempts = []
    for case in cases:
        for scope in scopes:
            payload = deepcopy(index[case]['input'])
            if allowed[scope] is not None:
                payload['results'] = [r for r in payload['results'] if r['source_system'].strip().lower() == allowed[scope]]
            bundle = ResearchBundle.model_validate(payload)
            for mode in ('model','guarded'):
                attempts.append({'attempt_id':case+':'+scope+':'+mode, 'scenario_id':case,
                                 'scope':scope,'mode':mode,'input':bundle.model_dump(),
                                 'request':request_body(bundle, policy, system, model)})
    hashes = {str(p.relative_to(ROOT)):digest(p) for p in [dataset_path,policy_path,prompt_path,
        ROOT/'src/releasetruth/research_model.py',ROOT/'src/releasetruth/research_policy.py',Path(__file__)]}
    plan = {'purpose':'engineering_pilot_not_final_evaluation','dataset_version':dataset['dataset_version'],
            'output_contract_version':OUTPUT_CONTRACT_VERSION,
            'label_status':dataset['label_status'],'model':model,'hashes':hashes,'attempts':attempts}
    return plan, policy, system


def execute(plan, policy, system, output, base_url, timeout):
    # Exclusive directory creation prevents overwrite and accidental reruns under
    # one run identity. A crash leaves started evidence for manual inspection.
    output.mkdir(parents=True, exist_ok=False)
    metadata = {'created_at_utc':datetime.now(timezone.utc).isoformat(), 'base_url':base_url,
                'timeout_seconds':timeout, 'plan':plan}
    try:
        metadata['git_commit'] = subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
        metadata['working_tree_dirty'] = bool(subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True).strip())
    except (OSError,subprocess.SubprocessError):
        metadata['git_commit'] = None
        metadata['working_tree_dirty'] = None
    (output/'manifest.json').write_text(json.dumps(metadata,indent=2)+'\n',encoding='utf-8')
    failures=0
    citation_rejections=0
    schema_valid_calls=0
    with (output/'attempts.jsonl').open('x',encoding='utf-8') as f:
        for attempt in plan['attempts']:
            append_event(f, {'event':'started','attempt_id':attempt['attempt_id']})
            result = run_attempt(ResearchBundle.model_validate(attempt['input']),policy,system,
                                 plan['model'],attempt['mode'],base_url,timeout)
            append_event(f, {'event':'completed','attempt_id':attempt['attempt_id'],'result':result})
            failures += result['error_type'] is not None
            citation_rejections += result['error_type'] == 'InvalidCitationError'
            schema_valid_calls += result.get('schema_valid') is True
            print(f"{attempt['attempt_id']}: {result['error_type'] or 'citation IDs valid; factual support unreviewed'}",flush=True)
    summary={'purpose':plan['purpose'],'attempted_model_calls':len(plan['attempts']),
             'output_contract_version':OUTPUT_CONTRACT_VERSION,
             'schema_valid_calls':schema_valid_calls,'citation_rejected_calls':citation_rejections,
             'execution_or_parse_failed_calls':failures-citation_rejections,
             'failed_model_calls':failures,'factual_support':'not_reviewed',
             'independent_label_review':'pending','repeated_evaluation':'not_performed'}
    (output/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    return int(failures > 0)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cases',default='RT-001')
    p.add_argument('--scopes',default='all_sources')
    p.add_argument('--model',default='qwen3.5:4b')
    p.add_argument('--base-url',default='http://localhost:11434')
    p.add_argument('--timeout',type=int,default=300)
    p.add_argument('--output',type=Path)
    p.add_argument('--execute',action='store_true')
    a=p.parse_args()
    if a.timeout <= 0:p.error('timeout must be positive')
    plan,policy,system=build_plan(a.cases.split(','),a.scopes.split(','),a.model)
    if not a.execute:
        print(json.dumps({'purpose':plan['purpose'],'planned_model_calls':len(plan['attempts']),
                          'executed_model_calls':0,'attempt_ids':[r['attempt_id'] for r in plan['attempts']]},indent=2))
        return 0
    if a.output is None:p.error('--execute requires a new --output directory')
    return execute(plan,policy,system,a.output,a.base_url,a.timeout)


if __name__=='__main__':
    raise SystemExit(main())
