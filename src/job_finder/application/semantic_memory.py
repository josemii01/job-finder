from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol


@dataclass(frozen=True)
class OfferMemoryRecord:
    memory_id: str
    offer_id: str
    saved_at: datetime | None
    company: str = ""
    total: int = 0


class SemanticMemory(Protocol):
    def save_profile(self, text: str) -> None:
        """Persist profile markdown (embedded text only)."""

    def save_evaluated_offer(
        self,
        *,
        offer_id: str,
        title: str,
        description: str,
        saved_at: datetime,
        company: str = "",
        total: int = 0,
    ) -> None:
        """Persist one evaluated offer; embed title + description only."""

    def list_offer_records(self) -> tuple[OfferMemoryRecord, ...]:
        """List stored offers (not the profile)."""

    def delete_offer_record(self, memory_id: str) -> None:
        """Remove one offer vector by Mem0 id."""
