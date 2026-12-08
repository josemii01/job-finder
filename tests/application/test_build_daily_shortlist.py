from datetime import UTC, datetime

import pytest

from job_finder.application.build_daily_shortlist import build_daily_shortlist
from job_finder.application.offer_state_store import OfferStatus
from job_finder.shared.errors import DomainError
from tests.domain.factories import make_criteria, make_offer


class FakeProfileSource:
    def load(self) -> str:
        return "developer profile"


class FakeCriteriaSource:
    def __init__(self, criteria):
        self._criteria = criteria

    def load(self):
        return self._criteria


class FakeOfferSource:
    def __init__(self, offers: tuple):
        self._offers = offers

    def collect(self) -> tuple:
        return self._offers


class InMemoryOfferStateStore:
    def __init__(self) -> None:
        self._status: dict[str, OfferStatus] = {}

    def mark(self, offer_id: str, status: OfferStatus, *, at: datetime) -> None:
        self._status[offer_id] = status

    def is_new(self, offer_id: str) -> bool:
        status = self.get_status(offer_id)
        return status is None or status is OfferStatus.DEFERRED

    def get_status(self, offer_id: str) -> OfferStatus | None:
        return self._status.get(offer_id)


class FakeRunBlocker:
    def __init__(self, *, blocked: bool = False) -> None:
        self._blocked = blocked

    def is_blocked(self) -> bool:
        return self._blocked


class FakeRunLogWriter:
    def __init__(self) -> None:
        self.entries: list[dict] = []

    def append(self, record: dict) -> None:
        self.entries.append(record)


FIXED_NOW = datetime(2026, 12, 7, 10, 0, tzinfo=UTC)


def _runner(
    *,
    offers: tuple,
    criteria=None,
    state: InMemoryOfferStateStore | None = None,
    blocked: bool = False,
):
    state = state or InMemoryOfferStateStore()
    log = FakeRunLogWriter()
    execute = build_daily_shortlist(
        profile_source=FakeProfileSource(),
        criteria_source=FakeCriteriaSource(criteria or make_criteria()),
        offer_source=FakeOfferSource(offers),
        state_store=state,
        run_blocker=FakeRunBlocker(blocked=blocked),
        run_log_writer=log,
        now=lambda: FIXED_NOW,
    )
    return execute, state, log


def test_scenario_1_at_most_five_with_scores_and_subscores() -> None:
    offers = tuple(make_offer(id=f"offer-{i}", title=f"Role {i}") for i in range(7))
    execute, _, log = _runner(offers=offers)
    shortlist = execute()

    assert len(shortlist.items) == 5
    for item in shortlist.items:
        assert item.score.total >= 70
        assert item.score.stack >= 0
    entry = log.entries[-1]
    assert entry["shortlist_count"] == 5
    assert entry["offers_collected"] == 7
    assert entry["skipped_already_seen"] == 0
    assert entry["excluded"] == 0
    assert entry["below_threshold"] == 0


def test_scenario_2_seen_offer_not_in_shortlist_on_second_run() -> None:
    offers = (make_offer(id="seen-1"), make_offer(id="fresh-2"))
    state = InMemoryOfferStateStore()
    state.mark("seen-1", OfferStatus.SEEN, at=FIXED_NOW)
    execute, state_after, _ = _runner(offers=offers, state=state)
    shortlist = execute()

    ids = {item.offer.id for item in shortlist.items}
    assert "seen-1" not in ids
    assert "fresh-2" in ids
    assert state_after.get_status("seen-1") == OfferStatus.SEEN
    assert state_after.get_status("fresh-2") == OfferStatus.SEEN


def test_scenario_3_empty_shortlist_marks_evaluated_as_seen() -> None:
    offers = (make_offer(id="low-1"), make_offer(id="low-2"))
    criteria = make_criteria(fit_threshold=100)
    execute, state, log = _runner(offers=offers, criteria=criteria)
    shortlist = execute()

    assert shortlist.items == ()
    assert state.get_status("low-1") == OfferStatus.SEEN
    assert state.get_status("low-2") == OfferStatus.SEEN
    assert log.entries[-1]["shortlist_count"] == 0


def test_deferred_offer_scored_then_seen() -> None:
    offers = (make_offer(id="def"), make_offer(id="other"))
    state = InMemoryOfferStateStore()
    state.mark("def", OfferStatus.DEFERRED, at=FIXED_NOW)
    execute, state_after, _ = _runner(offers=offers, state=state)
    shortlist = execute()

    ids = {item.offer.id for item in shortlist.items}
    assert "def" in ids
    assert state_after.get_status("def") == OfferStatus.SEEN


def test_rejected_and_applied_never_reopened() -> None:
    offers = (make_offer(id="rej"), make_offer(id="ok"))
    state = InMemoryOfferStateStore()
    state.mark("rej", OfferStatus.REJECTED, at=FIXED_NOW)
    execute, _, _ = _runner(offers=offers, state=state)
    shortlist = execute()

    assert {item.offer.id for item in shortlist.items} == {"ok"}


def test_cb_01_empty_source_no_error() -> None:
    execute, state, log = _runner(offers=())
    shortlist = execute()

    assert shortlist.items == ()
    assert state._status == {}
    assert log.entries[-1]["offers_collected"] == 0


def test_cb_02_run_block_prevents_start() -> None:
    offers = (make_offer(),)
    execute, state, log = _runner(offers=offers, blocked=True)

    with pytest.raises(DomainError) as exc_info:
        execute()

    assert exc_info.value.code == "run.blocked"
    assert state._status == {}
    assert log.entries == []
