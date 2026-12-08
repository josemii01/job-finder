from __future__ import annotations

from collections.abc import Callable
from typing import Any

from job_finder.application.offer_state_store import OfferStateStore, OfferStatus
from job_finder.application.run_brake import RunBrake
from job_finder.domain.job_card import JobCard, extract_job_cards
from job_finder.domain.models import Criteria, Offer
from job_finder.domain.offer_detail import extract_offer_detail
from job_finder.domain.risk_signal import RiskSignal, detect_risk
from job_finder.domain.search_url import (
    AI_JOB_SEARCH_INPUT,
    SearchPlan,
    build_search_steps,
    ensure_keywords_in_url,
    search_results_url,
)
from job_finder.domain.volume_budget import (
    VolumeBudget,
    can_open_offer,
    can_run_search,
    effective_open_cap,
    effective_search_cap,
    record_opened_offer,
    record_search,
)
from job_finder.shared.errors import validation_error

JOBS_HOME_URL = "https://www.linkedin.com/jobs/"
_CARD_SELECTOR = 'div[role="button"][componentkey^="job-card-component-ref-"]'
_NAV_TIMEOUT_MS = 60_000


class LinkedInJobSearch:
    def __init__(
        self,
        page: Any,
        criteria: Criteria,
        state_store: OfferStateStore,
        run_brake: RunBrake,
        *,
        sleep: Callable[[float], None] | None = None,
        plans: tuple[SearchPlan, ...] | None = None,
    ) -> None:
        self._page = page
        self._criteria = criteria
        self._state_store = state_store
        self._run_brake = run_brake
        self._sleep = sleep or (lambda _seconds: None)
        self._plans = plans or build_search_steps(criteria)
        limits = criteria.limits
        self._max_searches = effective_search_cap(limits)
        self._max_offers = effective_open_cap(limits)

    def collect(self) -> tuple[Offer, ...]:
        if not self._plans:
            raise validation_error(
                code="collect.no_searches",
                message="no search steps configured",
                field="searches",
            )
        budget = VolumeBudget()
        collected: list[Offer] = []
        zero_card_searches = 0

        for plan in self._plans:
            if not can_run_search(budget, max_searches=self._max_searches):
                break
            budget = record_search(budget)
            cards_found, budget = self._run_search_plan(plan, budget, collected)
            if cards_found == 0:
                zero_card_searches += 1

        if zero_card_searches == len(self._plans):
            raise validation_error(
                code="collect.zero_cards",
                message=(
                    "all searches returned zero job cards "
                    "(UI or query may have changed)"
                ),
                field="searches",
            )
        return tuple(collected)

    def _run_search_plan(
        self, plan: SearchPlan, budget: VolumeBudget, collected: list[Offer]
    ) -> tuple[int, VolumeBudget]:
        self._observe_risk()
        self._submit_ai_search(plan)
        self._observe_risk()
        cards = self._extract_visible_cards()
        if not cards:
            return 0, budget
        self._scroll_results()
        self._observe_risk()
        cards = self._extract_visible_cards()
        for card in cards:
            if not can_open_offer(budget, max_offers_opened=self._max_offers):
                break
            if not self._state_store.is_new(card.id):
                continue
            status = self._state_store.get_status(card.id)
            if status in (OfferStatus.REJECTED, OfferStatus.APPLIED):
                continue
            offer = self._open_card(card)
            if offer is None:
                continue
            collected.append(offer)
            budget = record_opened_offer(budget)
            self._sleep(0.2)
        return len(cards), budget

    def _submit_ai_search(self, plan: SearchPlan) -> None:
        self._goto(JOBS_HOME_URL)
        self._sleep(0.2)
        self._observe_risk()
        box = self._page.locator(AI_JOB_SEARCH_INPUT)
        box.fill(plan.query_text, timeout=_NAV_TIMEOUT_MS)
        box.press("Enter")
        self._wait_for_search_results_route()
        self._sleep(0.2)
        fixed = ensure_keywords_in_url(
            self._page.url,
            keywords=plan.keywords,
            geo_id=plan.geo_id,
        )
        if fixed != self._page.url:
            self._goto(fixed)
            self._sleep(0.2)
        elif plan.geo_id not in self._page.url:
            self._goto(search_results_url(keywords=plan.keywords, geo_id=plan.geo_id))
            self._sleep(0.2)

    def _goto(self, url: str) -> None:
        self._page.goto(
            url,
            timeout=_NAV_TIMEOUT_MS,
            wait_until="domcontentloaded",
        )

    def _wait_for_search_results_route(self) -> None:
        wait_url = getattr(self._page, "wait_for_url", None)
        if not callable(wait_url):
            return
        try:
            wait_url("**/jobs/search-results/**", timeout=_NAV_TIMEOUT_MS)
        except Exception:
            return

    def _scroll_results(self) -> None:
        self._page.mouse.wheel(0, 800)
        self._sleep(0.2)

    def _extract_visible_cards(self) -> tuple[JobCard, ...]:
        locator = self._page.locator(
            'div[componentkey^="job-card-component-ref-"]'
        ).first
        try:
            locator.wait_for(timeout=15_000, state="attached")
        except Exception:
            pass
        wait = getattr(self._page, "wait_for_timeout", None)
        if callable(wait):
            wait(500)
        return extract_job_cards(self._page.content())

    def _open_card(self, card: JobCard) -> Offer | None:
        self._observe_risk()
        selector = (
            f'div[role="button"][componentkey="job-card-component-ref-{card.id}"]'
        )
        self._page.locator(selector).click()
        self._sleep(0.2)
        self._observe_risk()
        detail = extract_offer_detail(self._page.content())
        if not detail.offer_id:
            detail = detail.model_copy(update={"offer_id": card.id})
        return Offer(
            id=detail.offer_id or card.id,
            title=card.title,
            description=detail.description,
            company=card.company,
            location=card.location,
        )

    def _observe_risk(self) -> None:
        iframe_srcs = self._visible_iframe_srcs()
        signal = detect_risk(
            url=self._page.url,
            title=_page_title(self._page),
            iframe_srcs=iframe_srcs,
        )
        if signal is not None:
            self._run_brake.engage(reason=_risk_message(signal))

    def _visible_iframe_srcs(self) -> tuple[str, ...]:
        frames = _page_frames(self._page)
        srcs: list[str] = []
        for frame in frames:
            url = getattr(frame, "url", "")
            if url and url != "about:blank":
                srcs.append(url)
        return tuple(srcs)


def _risk_message(signal: RiskSignal) -> str:
    return f"collection stopped: {signal.kind.value}"


def _page_title(page: Any) -> str:
    title = getattr(page, "title", "")
    if callable(title):
        return str(title())
    return str(title)


def _page_frames(page: Any) -> list[Any]:
    frames = getattr(page, "frames", ())
    if callable(frames):
        return list(frames())
    return list(frames)
