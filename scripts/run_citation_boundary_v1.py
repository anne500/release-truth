#!/usr/bin/env python3
"""Replay preserved pilot or run two new calls; publish a separate guarded view."""
import argparse
import hashlib
import json
from pathlib import Path
from run_research_pilot import ROOT, build_plan, execute
from releasetruth.citation_boundary_v1 import publication_view

RUNS = ('qwen-pilot-20261210-165006', 'qwen-ablation-20261210-165648',
        'qwen-coverage-20261210-170435')

def replay(paths, output):
    rows = []
    hashes = {}
    for path in paths:
        manifest = path / 'manifest.json'
        journal = path / 'attempts.jsonl'
        for source in (manifest, journal):
            hashes[str(source)] = hashlib.sha256(source.read_bytes()).hexdigest()
        plan = json.loads(manifest.read_text(encoding='utf-8'))['plan']
        inputs = {a['attempt_id']: a['input'] for a in plan['attempts']}
        seen = set()
        for line in journal.read_text(encoding='utf-8').splitlines():
            event = json.loads(line)
            if event['event'] != 'completed':
                continue
            key = event['attempt_id']
            if key in seen:
                raise ValueError('Duplicate completed attempt: ' + key)
            seen.add(key)
            rows.append({'attempt_id': key, 'run': path.name,
                         'publication': publication_view(inputs[key], event['result'])})
        if seen != set(inputs):
            raise ValueError('Incomplete journal: ' + str(path))
    counts = {s: sum(r['publication']['citation_status'] == s for r in rows)
              for s in ('pass', 'abstain', 'unavailable')}
    report = {'boundary_version': 'v1', 'source_sha256': hashes,
              'boundary_sha256': hashlib.sha256((ROOT / 'src/releasetruth/citation_boundary_v1.py').read_bytes()).hexdigest(),
              'responses': len(rows), 'counts': counts, 'rows': rows,
              'factual_support': 'not_reviewed'}
    with output.open('x', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
    print(json.dumps({'responses': len(rows), **counts}, indent=2))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--live', action='store_true')
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error('Output must not exist')
    if a.live:
        plan, policy, system = build_plan(['RT-001'], ['all_sources'], 'qwen3.5:4b')
        plan['purpose'] = 'citation_boundary_v1_targeted_live'
        # Explicit canonical identifiers; no reference verdict is supplied.
        system += '\nCopy exact source-record citation identifiers from the supplied records. For example, GitHub record GH-1 is github:GH-1, not source:GH-1. Do not cite bundle pointers or policy fields. If records exist, cite relevant records; if none exist, return an empty citation array.\n'
        from releasetruth.research_model import request_body
        from releasetruth.research_policy import ResearchBundle
        for row in plan['attempts']:
            row['request'] = request_body(ResearchBundle.model_validate(row['input']), policy, system, plan['model'])
        plan['hashes']['citation_boundary_live_prompt'] = hashlib.sha256(system.encode()).hexdigest()
        plan['hashes']['scripts/run_citation_boundary_v1.py'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        plan['hashes']['src/releasetruth/citation_boundary_v1.py'] = hashlib.sha256((ROOT / 'src/releasetruth/citation_boundary_v1.py').read_bytes()).hexdigest()
        code = execute(plan, policy, system, a.output, 'http://localhost:11434', 300)
        replay([a.output], a.output / 'publication.json')
        return code
    replay([ROOT / 'docs/verification/evidence' / run for run in RUNS], a.output)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
