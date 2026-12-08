from job_finder.domain.models import Limits
from job_finder.domain.volume_budget import (
    MAX_OPENED_OFFERS,
    MAX_SEARCHES,
    VolumeBudget,
    can_open_offer,
    can_run_search,
    effective_open_cap,
    effective_search_cap,
    record_opened_offer,
    record_search,
)


def test_search_and_open_caps() -> None:
    budget = VolumeBudget()
    for _ in range(MAX_SEARCHES):
        assert can_run_search(budget)
        budget = record_search(budget)
    assert can_run_search(budget) is False

    budget = VolumeBudget()
    for _ in range(MAX_OPENED_OFFERS):
        assert can_open_offer(budget)
        budget = record_opened_offer(budget)
    assert can_open_offer(budget) is False
    assert MAX_SEARCHES == 3
    assert MAX_OPENED_OFFERS == 30


def test_effective_caps_respect_yaml_and_domain_ceiling() -> None:
    limits = Limits(
        max_searches=10,
        max_offers_opened=100,
        max_profiles_visited=5,
        fit_threshold=70,
    )
    assert effective_search_cap(limits) == MAX_SEARCHES
    assert effective_open_cap(limits) == MAX_OPENED_OFFERS

    tight = Limits(
        max_searches=1,
        max_offers_opened=2,
        max_profiles_visited=1,
        fit_threshold=70,
    )
    budget = VolumeBudget()
    assert can_run_search(budget, max_searches=effective_search_cap(tight))
    budget = record_search(budget)
    assert can_run_search(budget, max_searches=effective_search_cap(tight)) is False
