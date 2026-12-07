from job_finder.domain.deduplication import unique_offers
from job_finder.domain.exclusion import exclude_offer
from job_finder.domain.fit_score import score_offer
from job_finder.domain.models import (
    Criteria,
    DomainModel,
    Exclusions,
    FitScore,
    Offer,
    Preferences,
    ScoredOffer,
    Shortlist,
    Weights,
)
from job_finder.domain.shortlist import SHORTLIST_LIMIT, build_shortlist
from job_finder.domain.volume_budget import (
    MAX_OPENED_OFFERS,
    MAX_SEARCHES,
    VolumeBudget,
    can_open_offer,
    can_run_search,
    record_opened_offer,
    record_search,
)

__all__ = [
    "Criteria",
    "DomainModel",
    "Exclusions",
    "FitScore",
    "MAX_OPENED_OFFERS",
    "MAX_SEARCHES",
    "Offer",
    "Preferences",
    "SHORTLIST_LIMIT",
    "ScoredOffer",
    "Shortlist",
    "VolumeBudget",
    "Weights",
    "build_shortlist",
    "can_open_offer",
    "can_run_search",
    "exclude_offer",
    "record_opened_offer",
    "record_search",
    "score_offer",
    "unique_offers",
]
