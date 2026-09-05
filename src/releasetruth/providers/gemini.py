from __future__ import annotations

import json
import os

import requests

from ..models import EvidenceRecord, ModelVerdict
from ..prompts import SYSTEM_PROMPT, evidence_prompt
from .base import InferenceProvider


class GeminiProvider(InferenceProvider):
    name = "gemini"

    def __init__(self, model: str | None = None, api_key: str | None = None) -> None:
        self.model = model or os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        self.api_key = api_key or os.environ["GEMINI_API_KEY"]
        self.base_url = os.getenv("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta")

    def evaluate(self, records: list[EvidenceRecord]) -> ModelVerdict:
        response = requests.post(
            f"{self.base_url}/models/{self.model}:generateContent",
            params={"key": self.api_key},
            headers={"Content-Type": "application/json"},
            json={
                "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
                "contents": [
                    {"role": "user", "parts": [{"text": evidence_prompt(records)}]}
                ],
                "generationConfig": {
                    "temperature": 0,
                    "responseMimeType": "application/json",
                },
            },
            timeout=120,
        )
        response.raise_for_status()
        content = response.json()["candidates"][0]["content"]["parts"][0]["text"]
        return ModelVerdict.model_validate(json.loads(content))
