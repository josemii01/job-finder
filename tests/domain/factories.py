from job_finder.domain.models import (
    Criteria,
    Exclusions,
    Limits,
    Offer,
    Preferences,
    SearchStep,
    Weights,
)


def make_weights(**overrides: int) -> Weights:
    data = {
        "stack": 30,
        "seniority": 20,
        "modality_location": 20,
        "salary": 10,
        "company_confidence": 10,
        "size": 10,
    }
    data.update(overrides)
    return Weights(**data)


def make_limits(**overrides: int) -> Limits:
    data = {
        "max_searches": 3,
        "max_offers_opened": 30,
        "max_profiles_visited": 3,
        "fit_threshold": 70,
    }
    data.update(overrides)
    return Limits(**data)


def make_search_step(**overrides: object) -> SearchStep:
    data: dict[str, object] = {
        "roles": ("desarrollador backend",),
        "locations": ("Madrid",),
        "modality": ("remote",),
        "posted_within": "f_TPR=r86400",
    }
    data.update(overrides)
    return SearchStep(**data)  # type: ignore[arg-type]


def make_preferences(**overrides: object) -> Preferences:
    data: dict[str, object] = {
        "desired_seniority": "mid",
        "accepted_languages": ("es", "en"),
        "missing_salary_does_not_penalize": True,
        "accepted_modalities": ("remote", "hybrid"),
        "accepted_locations": ("madrid", "spain"),
        "salary_minimum": 40000,
        "salary_maximum": 80000,
        "preferred_sizes": ("51-200",),
        "required_technologies": ("python",),
    }
    data.update(overrides)
    return Preferences(**data)  # type: ignore[arg-type]


def make_criteria(
    *,
    exclusions: Exclusions | None = None,
    weights: Weights | None = None,
    preferences: Preferences | None = None,
    limits: Limits | None = None,
    searches: tuple[SearchStep, ...] | None = None,
    trusted_companies: tuple[str, ...] = (),
    untrusted_companies: tuple[str, ...] = (),
    fit_threshold: int | None = None,
) -> Criteria:
    resolved_limits = limits or make_limits()
    if fit_threshold is not None:
        resolved_limits = make_limits(
            max_searches=resolved_limits.max_searches,
            max_offers_opened=resolved_limits.max_offers_opened,
            max_profiles_visited=resolved_limits.max_profiles_visited,
            fit_threshold=fit_threshold,
        )
    return Criteria(
        searches=searches or (make_search_step(),),
        limits=resolved_limits,
        preferences=preferences or make_preferences(),
        weights=weights or make_weights(),
        exclusions=exclusions or Exclusions(),
        trusted_companies=trusted_companies,
        untrusted_companies=untrusted_companies,
    )


def make_offer(**overrides: object) -> Offer:
    data: dict[str, object] = {
        "id": "offer-1",
        "title": "Python developer",
        "description": "Build APIs",
        "company": "Acme",
        "technologies": ("python",),
        "languages": ("en",),
        "seniority": "mid",
        "modality": "remote",
        "location": "Madrid, Spain",
        "salary_minimum": 50000,
        "salary_maximum": 70000,
        "sector": "software",
        "contract_type": "permanent",
        "size": "51-200",
    }
    data.update(overrides)
    return Offer(**data)  # type: ignore[arg-type]
