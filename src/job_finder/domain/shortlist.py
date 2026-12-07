from job_finder.domain.models import ScoredOffer, Shortlist

SHORTLIST_LIMIT = 5


def build_shortlist(
    scored: tuple[ScoredOffer, ...],
    *,
    threshold: int,
    limit: int = SHORTLIST_LIMIT,
) -> Shortlist:
    eligible = [item for item in scored if item.score.total >= threshold]
    eligible.sort(key=lambda item: item.score.total, reverse=True)
    return Shortlist(items=tuple(eligible[:limit]))
