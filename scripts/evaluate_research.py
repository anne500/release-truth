#!/usr/bin/env python3
"""Offline development conformance check. No model calls or production claims."""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from releasetruth.research_policy import ResearchBundle, ResearchPolicy, evaluate_research_bundle

SCOPES = {'all_sources': None, 'linear_only': 'linear', 'github_only': 'github', 'empty': ''}


def scoped_input(case_input: dict, scope: str) -> dict:
    data = deepcopy(case_input)
    wanted = SCOPES[scope]
    if wanted is not None:
        data['results'] = [r for r in data['results'] if r['source_system'].strip().lower() == wanted]
    return data


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(dataset_path: Path, policy_path: Path) -> dict:
    dataset = json.loads(dataset_path.read_text())
    policy = ResearchPolicy.model_validate_json(policy_path.read_text())
    if dataset['policy_version'] != policy.policy_version:
        raise ValueError('Dataset and policy versions differ')
    case_ids = [c['scenario_id'] for c in dataset['scenarios']]
    if len(case_ids) != len(set(case_ids)):
        raise ValueError('Duplicate scenario IDs')
    rows = []
    for case in dataset['scenarios']:
        if set(case['expected']) != set(SCOPES):
            raise ValueError(f"Missing/extra scope labels: {case['scenario_id']}")
        for scope in SCOPES:
            result = evaluate_research_bundle(ResearchBundle.model_validate(scoped_input(case['input'], scope)), policy)
            expected = case['expected'][scope]
            label_pass = (result.release_risk == expected['release_risk']
                          and result.recommendation == expected['recommendation'])
            rule_pass = scope != 'all_sources' or result.rule_id == case['expected_rule_id']
            rows.append({'scenario_id': case['scenario_id'], 'source_scope': scope,
                         'expected': expected, 'actual': result.model_dump(),
                         'passed': label_pass and rule_pass})
    return {
        'report_type': 'synthetic_development_conformance',
        'dataset_version': dataset['dataset_version'], 'label_status': dataset['label_status'],
        'policy_version': policy.policy_version,
        'dataset_sha256': sha256(dataset_path), 'policy_sha256': sha256(policy_path),
        'implementation_sha256': sha256(ROOT / 'src/releasetruth/research_policy.py'),
        'scenario_count': len(case_ids), 'condition_count': len(rows),
        'passed': sum(r['passed'] for r in rows),
        'failed': sum(not r['passed'] for r in rows),
        'model_calls': 0,
        'limitations': 'Draft policy-derived labels; cases used during development; not independent model accuracy or real-world safety evidence.',
        'conditions': rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', type=Path, default=ROOT / 'evaluation/scenarios-v1.json')
    parser.add_argument('--policy', type=Path, default=ROOT / 'policies/research-v3.json')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = run(args.dataset, args.policy)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'conditions'}, indent=2))
    for row in report['conditions']:
        if not row['passed']:
            print(json.dumps(row))
    return int(report['failed'] != 0)


if __name__ == '__main__':
    raise SystemExit(main())
