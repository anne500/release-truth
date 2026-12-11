"""Opt-in explanation publication boundary. Never changes a policy verdict."""
def assess_citations(bundle, model):
    allowed = {r['source_system'].strip().lower() + ':' + r['source_record_id'].strip()
               for r in bundle['results'] if r['source_system'].strip() and r['source_record_id'].strip()}
    if model is None:
        return {'citation_status': 'unavailable', 'display_reasoning': None,
                'allowed_ids': sorted(allowed), 'factual_support': 'not_reviewed'}
    ids = model['cited_evidence_ids']
    invalid = sorted(set(ids) - allowed)
    missing = bool(allowed and not ids)
    duplicate = len(ids) != len(set(ids))
    accepted = not (invalid or missing or duplicate)
    return {'citation_status': 'pass' if accepted else 'abstain',
            'invalid_ids': invalid, 'missing_citations': missing,
            'duplicate_citations': duplicate, 'allowed_ids': sorted(allowed),
            'display_reasoning': model['reasoning'] if accepted else None,
            'factual_support': 'not_reviewed'}

def publication_view(bundle, attempt):
    """Expose only deterministic verdict and citation-checked explanation."""
    checked = assess_citations(bundle, attempt['parsed_model'])
    return {'policy_verdict': attempt['baseline'], **checked}
