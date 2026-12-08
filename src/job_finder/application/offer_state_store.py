from datetime import datetime
from enum import StrEnum
from typing import Protocol


class OfferStatus(StrEnum):
    SEEN = "visto"
    REJECTED = "rechazado"
    APPLIED = "aplicado"
    DEFERRED = "pendiente"


class OfferStateStore(Protocol):
    def mark(self, offer_id: str, status: OfferStatus, *, at: datetime) -> None: ...

    def is_new(self, offer_id: str) -> bool: ...

    def get_status(self, offer_id: str) -> OfferStatus | None: ...
