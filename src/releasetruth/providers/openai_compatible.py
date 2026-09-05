from __future__ import annotations

import json
import os

import requests

from ..models import EvidenceRecord, ModelVerdict
from ..prompts import SYSTEM_PROMPT, evidence_prompt
from .base import InferenceProvider


class OpenAICompatibleProvider(InferenceProvider):
    def __init__(
        self,
        *,
        name: str,
        model: str,
        base_url: str,
        api_key: str,
    ) -> None:
        self.name = name
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

    def evaluate(self, records: list[EvidenceRecord]) -> ModelVerdict:
        response = requests.post(
            f"{self.base_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": self.model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": evidence_prompt(records)},
                ],
                "temperature": 0,
                "response_format": {"type": "json_object"},
            },
            timeout=120,
        )
        response.raise_for_status()
        content = response.json()["choices"][0]["message"]["content"]
        return ModelVerdict.model_validate(json.loads(content))


def from_openai_env() -> OpenAICompatibleProvider:
    return OpenAICompatibleProvider(
        name="openai",
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        api_key=os.environ["OPENAI_API_KEY"],
    )


def from_pipeshift_env() -> OpenAICompatibleProvider:
    return OpenAICompatibleProvider(
        name="pipeshift",
        model=os.getenv("PIPESHIFT_MODEL", "google/gemma-4-26B-A4B-it"),
        base_url=os.getenv("PIPESHIFT_BASE_URL", "https://api.pipeshift.com/api/v0"),
        api_key=os.environ["PIPESHIFT_API_KEY"],
    )
