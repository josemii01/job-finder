from job_finder.domain.models import DomainModel, Limits

MAX_SEARCHES = 3
MAX_OPENED_OFFERS = 30


class VolumeBudget(DomainModel):
    searches_used: int = 0
    offers_opened: int = 0


def effective_search_cap(limits: Limits | None = None) -> int:
    if limits is None:
        return MAX_SEARCHES
    return min(limits.max_searches, MAX_SEARCHES)


def effective_open_cap(limits: Limits | None = None) -> int:
    if limits is None:
        return MAX_OPENED_OFFERS
    return min(limits.max_offers_opened, MAX_OPENED_OFFERS)


def can_run_search(budget: VolumeBudget, *, max_searches: int = MAX_SEARCHES) -> bool:
    return budget.searches_used < max_searches


def can_open_offer(
    budget: VolumeBudget, *, max_offers_opened: int = MAX_OPENED_OFFERS
) -> bool:
    return budget.offers_opened < max_offers_opened


def record_search(budget: VolumeBudget) -> VolumeBudget:
    return budget.model_copy(update={"searches_used": budget.searches_used + 1})


def record_opened_offer(budget: VolumeBudget) -> VolumeBudget:
    return budget.model_copy(update={"offers_opened": budget.offers_opened + 1})
