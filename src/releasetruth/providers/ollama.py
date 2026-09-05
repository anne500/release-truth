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
        self.timeout_seconds = int(os.getenv("OLLAMA_TIMEOUT_SECONDS", "300"))
        self.num_predict = int(os.getenv("OLLAMA_NUM_PREDICT", "512"))
        self.keep_alive = os.getenv("OLLAMA_KEEP_ALIVE", "10m")
        self.think = os.getenv("OLLAMA_THINK", "false").strip().lower() in {"1", "true", "yes", "on"}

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
                "think": self.think,
                "format": "json",
                "keep_alive": self.keep_alive,
                "options": {
                    "temperature": 0,
                    "num_predict": self.num_predict,
                },
            },
            timeout=(10, self.timeout_seconds),
        )
        response.raise_for_status()
        content = response.json()["message"]["content"]
        return ModelVerdict.model_validate(json.loads(content))
