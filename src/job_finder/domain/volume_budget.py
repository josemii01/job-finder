from job_finder.domain.models import DomainModel

MAX_SEARCHES = 3
MAX_OPENED_OFFERS = 30


class VolumeBudget(DomainModel):
    searches_used: int = 0
    offers_opened: int = 0


def can_run_search(budget: VolumeBudget) -> bool:
    return budget.searches_used < MAX_SEARCHES


def can_open_offer(budget: VolumeBudget) -> bool:
    return budget.offers_opened < MAX_OPENED_OFFERS


def record_search(budget: VolumeBudget) -> VolumeBudget:
    return budget.model_copy(update={"searches_used": budget.searches_used + 1})


def record_opened_offer(budget: VolumeBudget) -> VolumeBudget:
    return budget.model_copy(update={"offers_opened": budget.offers_opened + 1})
