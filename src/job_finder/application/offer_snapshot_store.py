from typing import Protocol

from job_finder.domain.models import OfferSnapshot


class OfferSnapshotStore(Protocol):
    def save(self, snapshot: OfferSnapshot) -> None: ...

    def load(self, offer_id: str) -> OfferSnapshot | None: ...
