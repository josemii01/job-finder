from __future__ import annotations

from urllib.parse import parse_qs, urlencode, urlparse

from job_finder.domain.models import Criteria, DomainModel, SearchStep
from job_finder.shared.errors import validation_error

# AI job search box (locale varies; LinkedIn UI Dec 2026).
AI_JOB_SEARCH_INPUT = (
    "input[placeholder='Describe the job you want'], "
    "input[placeholder*='Describe el empleo'], "
    "input[placeholder*='Describe the job']"
)
SEARCH_RESULTS_PATH = "/jobs/search-results/"

_GEO_ID_BY_NAME: dict[str, str] = {
    "unión europea": "91000000",
    "union europea": "91000000",
    "european union": "91000000",
    "eu": "91000000",
    "europa": "91000000",
    "españa": "105646813",
    "spain": "105646813",
    "españa (país)": "105646813",
    "polonia": "105072130",
    "poland": "105072130",
    "polska": "105072130",
}


class SearchPlan(DomainModel):
    query_text: str
    keywords: str
    geo_id: str
    location_label: str


def resolve_geo_id(location: str) -> str:
    key = location.strip().casefold()
    if key not in _GEO_ID_BY_NAME:
        raise validation_error(
            code="searches.locations.unknown",
            message=f"location not in geo map: {location}",
            field="searches.locations",
        )
    return _GEO_ID_BY_NAME[key]


def build_query_text(
    roles: tuple[str, ...],
    modalities: tuple[str, ...],
    *,
    posted_within: str | None = None,
) -> str:
    parts: list[str] = []
    if roles:
        parts.append(" ".join(roles))
    if modalities:
        if len(modalities) == 1:
            parts.append(modalities[0])
        else:
            parts.append(" or ".join(modalities))
    recency = _recency_phrase(posted_within)
    if recency:
        parts.append(recency)
    return " ".join(part.strip() for part in parts if part.strip())


def _recency_phrase(posted_within: str | None) -> str:
    if not posted_within:
        return ""
    if "r86400" in posted_within:
        return "past 24 hours"
    return ""


def search_results_url(*, keywords: str, geo_id: str) -> str:
    query = urlencode({"keywords": keywords, "geoId": geo_id})
    return f"https://www.linkedin.com{SEARCH_RESULTS_PATH}?{query}"


def ensure_keywords_in_url(current_url: str, *, keywords: str, geo_id: str) -> str:
    parsed = urlparse(current_url)
    params = parse_qs(parsed.query)
    has_keywords = bool(params.get("keywords", [""])[0].strip())
    has_geo = params.get("geoId", [""])[0] == geo_id
    if SEARCH_RESULTS_PATH not in parsed.path:
        return search_results_url(keywords=keywords, geo_id=geo_id)
    if not has_keywords or not has_geo:
        return search_results_url(keywords=keywords, geo_id=geo_id)
    return current_url


def build_search_steps(criteria: Criteria) -> tuple[SearchPlan, ...]:
    plans: list[SearchPlan] = []
    for step in criteria.searches:
        plans.append(_plan_from_step(step))
    return tuple(plans)


def _plan_from_step(step: SearchStep) -> SearchPlan:
    location = step.locations[0]
    geo_id = resolve_geo_id(location)
    query_text = build_query_text(
        step.roles, step.modality, posted_within=step.posted_within
    )
    return SearchPlan(
        query_text=query_text,
        keywords=query_text,
        geo_id=geo_id,
        location_label=location,
    )
