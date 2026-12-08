from collections.abc import Callable
from datetime import UTC, datetime

from job_finder.application.criteria_source import CriteriaSource
from job_finder.application.offer_source import OfferSource
from job_finder.application.offer_state_store import OfferStateStore, OfferStatus
from job_finder.application.profile_source import ProfileSource
from job_finder.application.run_blocker import RunBlocker
from job_finder.application.run_log_writer import RunLogWriter
from job_finder.application.semantic_memory import SemanticMemory
from job_finder.domain.deduplication import unique_offers
from job_finder.domain.exclusion import exclude_offer
from job_finder.domain.fit_score import score_offer
from job_finder.domain.models import ScoredOffer, Shortlist
from job_finder.domain.profile_terms import extract_profile_terms
from job_finder.domain.shortlist import build_shortlist
from job_finder.shared.errors import validation_error


def build_daily_shortlist(
    *,
    profile_source: ProfileSource,
    criteria_source: CriteriaSource,
    offer_source: OfferSource,
    state_store: OfferStateStore,
    run_blocker: RunBlocker,
    run_log_writer: RunLogWriter,
    semantic_memory: SemanticMemory | None = None,
    now: Callable[[], datetime] | None = None,
) -> Callable[[], Shortlist]:
    clock = now or (lambda: datetime.now(UTC))

    def execute() -> Shortlist:
        if run_blocker.is_blocked():
            raise validation_error(
                code="run.blocked",
                message="run blocked: remove data/run-block manually",
                field="run-block",
            )
        criteria = criteria_source.load()
        profile_text = profile_source.load()
        profile_terms = extract_profile_terms(profile_text)
        collected = unique_offers(offer_source.collect())
        instant = clock()
        skipped_already_seen = int(getattr(offer_source, "skipped_already_seen", 0))
        threshold = criteria.limits.fit_threshold

        scored: list[ScoredOffer] = []
        excluded = 0
        for offer in collected:
            if not state_store.is_new(offer.id):
                continue
            if exclude_offer(offer, criteria):
                excluded += 1
                continue
            fit = score_offer(offer, criteria, profile_terms=profile_terms)
            scored.append(ScoredOffer(offer=offer, score=fit))

        below_threshold = sum(1 for item in scored if item.score.total < threshold)

        shortlist = build_shortlist(
            tuple(scored),
            threshold=threshold,
        )

        for offer in collected:
            state_store.mark(offer.id, OfferStatus.SEEN, at=instant)

        run_log_writer.append(
            {
                "started_at": instant.replace(microsecond=0)
                .isoformat()
                .replace("+00:00", "Z"),
                "offers_collected": len(collected),
                "skipped_already_seen": skipped_already_seen,
                "excluded": excluded,
                "below_threshold": below_threshold,
                "shortlist_count": len(shortlist.items),
            }
        )
        if semantic_memory is not None:
            _persist_semantic_memory(
                semantic_memory,
                profile_text=profile_text,
                scored=scored,
                instant=instant,
            )
        return shortlist

    return execute


def _persist_semantic_memory(
    memory: SemanticMemory,
    *,
    profile_text: str,
    scored: list[ScoredOffer],
    instant: datetime,
) -> None:
    from job_finder.shared.errors import DomainError

    try:
        memory.save_profile(profile_text)
        for item in scored:
            offer = item.offer
            memory.save_evaluated_offer(
                offer_id=offer.id,
                title=offer.title,
                description=offer.description,
                saved_at=instant,
                company=offer.company,
                total=item.score.total,
            )
    except DomainError:
        pass
