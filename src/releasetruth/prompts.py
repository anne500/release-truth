from __future__ import annotations

import json

from .models import EvidenceRecord

SYSTEM_PROMPT = """You are ReleaseTruth, an evidence-grounded release-readiness judge for Build, Release, and Integration engineering.

Evaluate only the supplied evidence. Do not invent missing facts.
A reliable GO decision requires both Linear delivery evidence and GitHub engineering evidence.
An open release blocker overrides a Done delivery claim.

Return only valid JSON with exactly these fields:
- release_risk: LOW | MEDIUM | HIGH | CRITICAL
- recommendation: GO | REVIEW | NO-GO
- contradiction: string
- sources_used: array of strings
- reasoning: string
"""


def evidence_prompt(records: list[EvidenceRecord]) -> str:
    payload = [r.model_dump() for r in records]
    return (
        "Evaluate the following release evidence and return the required JSON verdict.\n\n"
        + json.dumps(payload, indent=2)
    )
