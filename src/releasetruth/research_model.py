"""Actual Ollama pilot calls with separate raw/guarded results and durable records."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import time
from typing import Literal

from pydantic import BaseModel, ConfigDict
import requests

from .research_policy import ResearchBundle, ResearchPolicy, evaluate_research_bundle

OUTPUT_CONTRACT_VERSION = 'research-output-v2'


class ModelResponse(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True)
    release_risk: Literal['LOW', 'MEDIUM', 'HIGH', 'CRITICAL']
    recommendation: Literal['GO', 'REVIEW', 'NO-GO']
    rule_id: Literal['R01_SCOPE', 'R02_CLOCK', 'R03_IDENTITY', 'R04_CONFLICT',
                     'R05_CONTRADICTION', 'R06_BLOCKER', 'R07_FRESHNESS',
                     'R08_COVERAGE', 'R09_DELIVERY', 'R10_ENGINEERING', 'R11_READY']
    reasoning: str
    cited_evidence_ids: list[str]


def request_body(bundle: ResearchBundle, policy: ResearchPolicy, system: str, model: str) -> dict:
    return {
        'model': model, 'messages': [
            {'role': 'system', 'content': system},
            {'role': 'user', 'content': json.dumps({'policy': policy.model_dump(), 'bundle': bundle.model_dump()}, sort_keys=True)},
        ], 'stream': False, 'think': False, 'format': 'json',
        'options': {'temperature': 0, 'num_predict': 768},
    }


def run_attempt(bundle, policy, system, model, mode, base_url, timeout, post=requests.post):
    if mode not in {'model', 'guarded'}:
        raise ValueError('Mode must be model or guarded')
    baseline = evaluate_research_bundle(bundle, policy).model_dump()
    body = request_body(bundle, policy, system, model)
    record = {
        'output_contract_version': OUTPUT_CONTRACT_VERSION,
        'timestamp_utc': datetime.now(timezone.utc).isoformat(),
        'mode': mode, 'provider': 'ollama', 'model_requested': model,
        'policy_version': policy.policy_version,
        'request_sha256': hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest(),
        'baseline': baseline, 'raw_response': None, 'parsed_model': None,
        'json_valid': False, 'schema_valid': False, 'error_type': None,
        'final': baseline if mode == 'guarded' else None,
        'degraded': False, 'citation_ids_valid': None,
        'invalid_citation_ids': [], 'model_output_status': 'unavailable',
        'factual_support': 'not_reviewed', 'elapsed_ms': None,
        'prompt_eval_count': None, 'eval_count': None,
    }
    start = time.perf_counter()
    try:
        response = post(base_url.rstrip('/') + '/api/chat', json=body, timeout=(10, timeout))
        response.raise_for_status()
        data = response.json()
        record['raw_response'] = data
        content = data['message']['content']
        parsed = json.loads(content)
        record['json_valid'] = True
        result = ModelResponse.model_validate(parsed)
        record['schema_valid'] = True
        record['parsed_model'] = result.model_dump()
        known = {r.source_system.strip().lower()+':'+r.source_record_id.strip() for r in bundle.results}
        record['invalid_citation_ids'] = sorted(set(result.cited_evidence_ids) - known)
        record['citation_ids_valid'] = not record['invalid_citation_ids']
        record['model_returned'] = data.get('model')
        record['prompt_eval_count'] = data.get('prompt_eval_count')
        record['eval_count'] = data.get('eval_count')
        if not record['citation_ids_valid']:
            # Keep the original model answer for research, but do not accept it
            # as a final answer. Never repair a citation by guessing its source.
            record['model_output_status'] = 'rejected_invalid_citations'
            record['error_type'] = 'InvalidCitationError'
            record['degraded'] = mode == 'guarded'
        elif mode == 'model':
            record['final'] = result.model_dump()
            record['model_output_status'] = 'citation_ids_valid_support_unreviewed'
        else:
            record['model_output_status'] = 'citation_ids_valid_support_unreviewed'
    except (requests.RequestException, ValueError, KeyError, IndexError, TypeError) as exc:
        record['error_type'] = type(exc).__name__
        record['degraded'] = mode == 'guarded'
    record['elapsed_ms'] = round((time.perf_counter()-start)*1000, 3)
    return record
