from __future__ import annotations

from .base import InferenceProvider
from .gemini import GeminiProvider
from .ollama import OllamaProvider
from .openai_compatible import from_openai_env, from_pipeshift_env


def get_provider(name: str) -> InferenceProvider:
    normalized = name.strip().lower()
    if normalized == "ollama":
        return OllamaProvider()
    if normalized == "gemini":
        return GeminiProvider()
    if normalized == "openai":
        return from_openai_env()
    if normalized == "pipeshift":
        return from_pipeshift_env()
    raise ValueError(
        f"Unknown provider '{name}'. Choose one of: ollama, gemini, openai, pipeshift."
    )
