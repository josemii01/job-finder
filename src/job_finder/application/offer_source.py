from typing import Protocol

from job_finder.domain.models import Offer


class OfferSource(Protocol):
    def collect(self) -> tuple[Offer, ...]: ...
