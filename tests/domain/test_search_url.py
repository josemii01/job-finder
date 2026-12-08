from urllib.parse import parse_qs, urlparse

import pytest

from job_finder.domain.search_url import (
    build_query_text,
    build_search_steps,
    ensure_keywords_in_url,
    resolve_geo_id,
    search_results_url,
)
from job_finder.shared.errors import DomainError
from tests.domain.factories import make_criteria, make_search_step


def test_resolve_geo_id_spain_and_synonyms() -> None:
    assert resolve_geo_id("España") == "105646813"
    assert resolve_geo_id("Spain") == "105646813"


def test_resolve_geo_id_rejects_unknown_location() -> None:
    with pytest.raises(DomainError) as exc_info:
        resolve_geo_id("Madrid")
    assert exc_info.value.field == "searches.locations"


def test_build_query_text_includes_roles_modalities_and_recency() -> None:
    text = build_query_text(
        ("Python developer",),
        ("remote", "hybrid"),
        posted_within="f_TPR=r86400",
    )
    assert "Python developer" in text
    assert "remote or hybrid" in text
    assert "past 24 hours" in text


def test_search_results_url_uses_search_results_path() -> None:
    url = search_results_url(keywords="python remote", geo_id="105646813")
    parsed = urlparse(url)
    assert "/jobs/search-results/" in parsed.path
    qs = parse_qs(parsed.query)
    assert qs["keywords"] == ["python remote"]
    assert qs["geoId"] == ["105646813"]


def test_ensure_keywords_adds_missing_keywords() -> None:
    current = (
        "https://www.linkedin.com/jobs/search-results/"
        "?origin=JOBS_HOME_SEARCH_BUTTON&geoId=105646813"
    )
    fixed = ensure_keywords_in_url(
        current, keywords="backend remote", geo_id="105646813"
    )
    qs = parse_qs(urlparse(fixed).query)
    assert qs["keywords"] == ["backend remote"]


def test_build_search_steps_from_criteria() -> None:
    criteria = make_criteria(
        searches=(
            make_search_step(
                roles=("backend",),
                locations=("Spain",),
                modality=("remote",),
            ),
        )
    )
    plans = build_search_steps(criteria)
    assert len(plans) == 1
    assert plans[0].geo_id == "105646813"
