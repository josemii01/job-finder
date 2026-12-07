from job_finder.domain.models import Offer


def unique_offers(offers: tuple[Offer, ...]) -> tuple[Offer, ...]:
    seen: set[str] = set()
    kept: list[Offer] = []
    for offer in offers:
        if offer.id in seen:
            continue
        seen.add(offer.id)
        kept.append(offer)
    return tuple(kept)
