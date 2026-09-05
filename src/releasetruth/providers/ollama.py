from __future__ import annotations

import json
import os

import requests

from ..models import EvidenceRecord, ModelVerdict
from ..prompts import SYSTEM_PROMPT, evidence_prompt
from .base import InferenceProvider


class OllamaProvider(InferenceProvider):
    name = "ollama"

    def __init__(self, model: str | None = None, base_url: str | None = None) -> None:
        self.model = model or os.getenv("OLLAMA_MODEL", "qwen3.5:4b")
        self.base_url = (base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")).rstrip("/")

    def evaluate(self, records: list[EvidenceRecord]) -> ModelVerdict:
        response = requests.post(
            f"{self.base_url}/api/chat",
            json={
                "model": self.model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": evidence_prompt(records)},
                ],
                "stream": False,
                "format": "json",
                "options": {"temperature": 0},
            },
            timeout=120,
        )
        response.raise_for_status()
        content = response.json()["message"]["content"]
        return ModelVerdict.model_validate(json.loads(content))
