from job_finder.domain.volume_budget import (
    MAX_OPENED_OFFERS,
    MAX_SEARCHES,
    VolumeBudget,
    can_open_offer,
    can_run_search,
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
