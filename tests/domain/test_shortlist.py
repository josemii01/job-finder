from job_finder.domain.fit_score import score_offer
from job_finder.domain.models import ScoredOffer
from job_finder.domain.shortlist import SHORTLIST_LIMIT, build_shortlist
from tests.domain.factories import make_criteria, make_offer


def _scored(offer_id: str, total: int | None = None) -> ScoredOffer:
    criteria = make_criteria(shortlist_threshold=70)
    offer = make_offer(id=offer_id)
    score = score_offer(offer, criteria)
    if total is None:
        return ScoredOffer(offer=offer, score=score)
    return ScoredOffer(offer=offer, score=score.model_copy(update={"total": total}))


def test_shortlist_keeps_top_five_above_threshold() -> None:
    scored = tuple(
        _scored(f"o{n}", total=score)
        for n, score in enumerate((95, 90, 88, 85, 80, 75, 60), start=1)
    )
    result = build_shortlist(scored, threshold=70)
    assert len(result.items) == SHORTLIST_LIMIT
    assert [item.offer.id for item in result.items] == ["o1", "o2", "o3", "o4", "o5"]
    assert all(item.score.total >= 70 for item in result.items)


def test_shortlist_empty_when_none_meet_threshold() -> None:
    scored = tuple(_scored(f"o{n}", total=40) for n in range(3))
    result = build_shortlist(scored, threshold=70)
    assert result.items == ()
