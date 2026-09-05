from __future__ import annotations

from abc import ABC, abstractmethod

from ..models import EvidenceRecord, ModelVerdict


class InferenceProvider(ABC):
    name: str
    model: str

    @abstractmethod
    def evaluate(self, records: list[EvidenceRecord]) -> ModelVerdict:
        """Return a structured verdict from supplied evidence."""
        raise NotImplementedError
