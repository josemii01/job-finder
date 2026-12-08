from pathlib import Path

import pytest

from job_finder.application.offer_state_store import OfferStatus
from job_finder.domain.models import Limits
from job_finder.domain.search_url import SearchPlan, build_search_steps
from job_finder.infrastructure.browser.linkedin_jobs import LinkedInJobSearch
from job_finder.infrastructure.storage.run_block import FileRunBrake
from job_finder.shared.errors import DomainError
from job_finder.shared.project_paths import PROJECT_ROOT
from tests.domain.factories import make_criteria, make_search_step


class FakeLocator:
    def __init__(self, page: "FakePage") -> None:
        self._page = page

    def fill(self, _text: str, **_: object) -> None:
        return None

    def wait_for(self, **_: object) -> None:
        return None

    def press(self, _key: str) -> None:
        self._page.url = (
            "https://www.linkedin.com/jobs/search-results/"
            "?origin=JOBS_HOME_SEARCH_BUTTON"
        )

    def click(self) -> None:
        self._page._detail_mode = True


class FakeMouse:
    def __init__(self, page: "FakePage") -> None:
        self._page = page

    def wheel(self, _dx: int, _dy: int) -> None:
        return None


class FakePage:
    def __init__(
        self,
        *,
        list_html: str,
        detail_html: str,
        url: str = "https://www.linkedin.com/jobs/",
        title: str = "Jobs search",
    ) -> None:
        self._list_html = list_html
        self._detail_html = detail_html
        self._detail_mode = False
        self.url = url
        self._title = title
        self.mouse = FakeMouse(self)

    def title(self) -> str:
        return self._title

    def goto(self, url: str, **_: object) -> None:
        self.url = url
        self._detail_mode = False

    def locator(self, _selector: str) -> FakeLocator:
        chain = FakeLocator(self)

        class _First:
            def wait_for(self, **kwargs: object) -> None:
                chain.wait_for(**kwargs)

        chain.first = _First()  # type: ignore[attr-defined]
        return chain

    def content(self) -> str:
        if self._detail_mode:
            return self._detail_html
        return self._list_html

    def frames(self) -> list:
        return []

    def wait_for_timeout(self, _ms: int) -> None:
        return None

    def wait_for_url(self, _pattern: str, **_: object) -> None:
        return None


class FakeStateStore:
    def __init__(self, *, new_ids: set[str] | None = None) -> None:
        self._status: dict[str, OfferStatus] = {}
        self._new_ids = new_ids

    def mark(self, offer_id: str, status: OfferStatus, *, at) -> None:
        self._status[offer_id] = status

    def is_new(self, offer_id: str) -> bool:
        if self._new_ids is not None:
            return offer_id in self._new_ids
        status = self.get_status(offer_id)
        return status is None or status is OfferStatus.DEFERRED

    def get_status(self, offer_id: str) -> OfferStatus | None:
        return self._status.get(offer_id)


def _html_files() -> tuple[str, str, str]:
    fixtures = PROJECT_ROOT / "tests" / "fixtures"
    return (
        (fixtures / "ai_job_list.html").read_text(encoding="utf-8"),
        (fixtures / "ai_job_detail.html").read_text(encoding="utf-8"),
        (fixtures / "ai_job_list_empty.html").read_text(encoding="utf-8"),
    )


def test_collect_counts_skipped_already_seen(tmp_path: Path) -> None:
    from datetime import UTC, datetime

    list_html, detail_html, _ = _html_files()
    page = FakePage(list_html=list_html, detail_html=detail_html)
    criteria = make_criteria(
        limits=Limits(
            max_searches=1,
            max_offers_opened=5,
            max_profiles_visited=5,
            fit_threshold=70,
        ),
        searches=(make_search_step(locations=("Spain",)),),
    )
    store = FakeStateStore()
    store.mark("9001", OfferStatus.SEEN, at=datetime(2026, 12, 7, tzinfo=UTC))
    collector = LinkedInJobSearch(
        page,
        criteria,
        store,
        FileRunBrake(tmp_path / "run-block"),
        sleep=lambda _s: None,
        plans=build_search_steps(criteria),
    )
    offers = collector.collect()
    assert len(offers) == 1
    assert collector.skipped_already_seen == 1


def test_collect_opens_offers_from_fixture_list(tmp_path: Path) -> None:
    list_html, detail_html, _ = _html_files()
    page = FakePage(list_html=list_html, detail_html=detail_html)
    criteria = make_criteria(
        limits=Limits(
            max_searches=1,
            max_offers_opened=2,
            max_profiles_visited=1,
            fit_threshold=70,
        ),
        searches=(make_search_step(locations=("Spain",)),),
    )
    collector = LinkedInJobSearch(
        page,
        criteria,
        FakeStateStore(new_ids={"9001", "9002"}),
        FileRunBrake(tmp_path / "run-block"),
        sleep=lambda _s: None,
        plans=build_search_steps(criteria),
    )
    offers = collector.collect()
    assert len(offers) == 2
    assert offers[0].id == "9001"
    assert "Python" in offers[0].title


def test_search_and_open_caps_from_limits(tmp_path: Path) -> None:
    list_html, detail_html, _ = _html_files()
    page = FakePage(list_html=list_html, detail_html=detail_html)
    plan = SearchPlan(
        query_text="backend remote",
        keywords="backend remote",
        geo_id="105646813",
        location_label="Spain",
    )
    criteria = make_criteria(
        limits=Limits(
            max_searches=2,
            max_offers_opened=1,
            max_profiles_visited=1,
            fit_threshold=70,
        )
    )
    searches_run = {"count": 0}
    original_goto = page.goto

    def counting_goto(url: str, **_: object) -> None:
        if "/jobs/" in url:
            searches_run["count"] += 1
        original_goto(url)

    page.goto = counting_goto  # type: ignore[method-assign]
    collector = LinkedInJobSearch(
        page,
        criteria,
        FakeStateStore(new_ids={"9001", "9002"}),
        FileRunBrake(tmp_path / "run-block"),
        sleep=lambda _s: None,
        plans=(plan, plan),
    )
    offers = collector.collect()
    assert len(offers) == 1
    assert searches_run["count"] >= 1


def test_risk_triggers_run_block(tmp_path: Path) -> None:
    list_html, _, _ = _html_files()
    page = FakePage(
        list_html=list_html,
        detail_html="",
        url="https://www.linkedin.com/checkpoint/captcha",
        title="Security",
    )
    criteria = make_criteria(
        searches=(make_search_step(locations=("Spain",)),),
    )
    brake_path = tmp_path / "run-block"
    collector = LinkedInJobSearch(
        page,
        criteria,
        FakeStateStore(),
        FileRunBrake(brake_path),
        sleep=lambda _s: None,
        plans=build_search_steps(criteria),
    )
    with pytest.raises(DomainError) as exc_info:
        collector.collect()
    assert exc_info.value.code == "run.risk"
    assert brake_path.is_file()


def test_one_empty_search_continues_with_next(tmp_path: Path) -> None:
    list_html, detail_html, empty_html = _html_files()
    page = FakePage(list_html=empty_html, detail_html=detail_html)
    content_calls = {"n": 0}

    def content_switch() -> str:
        content_calls["n"] += 1
        if content_calls["n"] == 1:
            return empty_html
        return list_html

    page.content = content_switch  # type: ignore[method-assign]
    plan_a = SearchPlan(
        query_text="a",
        keywords="a",
        geo_id="105646813",
        location_label="Spain",
    )
    plan_b = SearchPlan(
        query_text="b",
        keywords="b",
        geo_id="105646813",
        location_label="Spain",
    )
    criteria = make_criteria()
    collector = LinkedInJobSearch(
        page,
        criteria,
        FakeStateStore(new_ids={"9001", "9002"}),
        FileRunBrake(tmp_path / "run-block"),
        sleep=lambda _s: None,
        plans=(plan_a, plan_b),
    )
    offers = collector.collect()
    assert len(offers) >= 1


def test_all_searches_empty_fails_batch(tmp_path: Path) -> None:
    _, _, empty_html = _html_files()
    page = FakePage(list_html=empty_html, detail_html="")
    criteria = make_criteria(
        searches=(make_search_step(locations=("Spain",)),),
    )
    collector = LinkedInJobSearch(
        page,
        criteria,
        FakeStateStore(),
        FileRunBrake(tmp_path / "run-block"),
        sleep=lambda _s: None,
        plans=build_search_steps(criteria),
    )
    with pytest.raises(DomainError) as exc_info:
        collector.collect()
    assert exc_info.value.code == "collect.zero_cards"


def test_fixture_list_must_produce_cards() -> None:
    from job_finder.domain.job_card import extract_job_cards

    list_html, _, _ = _html_files()
    cards = extract_job_cards(list_html)
    assert len(cards) >= 2
