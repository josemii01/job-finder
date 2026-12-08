from decimal import ROUND_HALF_UP, Decimal

from job_finder.domain.modality import (
    effective_modality,
    is_remote,
    location_matches,
    modality_accepted,
)
from job_finder.domain.models import Criteria, FitScore, Offer, Preferences, Weights
from job_finder.domain.profile_terms import ProfileTerms
from job_finder.domain.seniority import band_distance, seniority_band
from job_finder.domain.text_match import contains_term, in_list


def nearest_int(value: float) -> int:
    return int(Decimal(str(value)).to_integral_value(rounding=ROUND_HALF_UP))


def score_offer(
    offer: Offer,
    criteria: Criteria,
    *,
    profile_terms: ProfileTerms | None = None,
) -> FitScore:
    stack = _stack_score(offer, criteria.preferences, profile_terms)
    seniority = _seniority_score(offer, criteria.preferences)
    modality_location = _modality_location_score(offer, criteria.preferences)
    salary = _salary_score(offer, criteria.preferences)
    company_confidence = _company_confidence_score(offer, criteria)
    size = _size_score(offer, criteria.preferences)
    total = _weighted_total(
        FitScore(
            stack=stack,
            seniority=seniority,
            modality_location=modality_location,
            salary=salary,
            company_confidence=company_confidence,
            size=size,
            total=0,
        ),
        criteria.weights,
    )
    return FitScore(
        stack=stack,
        seniority=seniority,
        modality_location=modality_location,
        salary=salary,
        company_confidence=company_confidence,
        size=size,
        total=total,
    )


def _weighted_total(parts: FitScore, weights: Weights) -> int:
    raw = (
        parts.stack * weights.stack
        + parts.seniority * weights.seniority
        + parts.modality_location * weights.modality_location
        + parts.salary * weights.salary
        + parts.company_confidence * weights.company_confidence
        + parts.size * weights.size
    ) / 100
    return nearest_int(raw)


def _stack_score(
    offer: Offer,
    preferences: Preferences,
    profile_terms: ProfileTerms | None,
) -> int:
    _ = profile_terms
    required = preferences.required_technologies
    if not required:
        return 100
    matches = sum(1 for tech in required if _technology_mentioned(offer, tech))
    return nearest_int(100 * matches / len(required))


def _technology_mentioned(offer: Offer, tech: str) -> bool:
    if in_list(tech, offer.technologies):
        return True
    text = f"{offer.title}\n{offer.description}"
    return contains_term(text, tech)


def offer_seniority_band(offer: Offer) -> str | None:
    return seniority_band(offer.seniority) or seniority_band(offer.title)


def _seniority_score(offer: Offer, preferences: Preferences) -> int:
    offer_band = offer_seniority_band(offer)
    desired = seniority_band(preferences.desired_seniority)
    if offer_band is None:
        return 40
    distance = band_distance(offer_band, desired)
    if distance is None:
        return 40
    if distance == 0:
        return 100
    if distance == 1:
        return 50
    return 0


def _modality_location_score(offer: Offer, preferences: Preferences) -> int:
    modality = effective_modality(offer.modality, offer.location)
    if not modality_accepted(modality, preferences.accepted_modalities):
        return 0
    remote_ok = is_remote(modality) and any(
        is_remote(item) for item in preferences.accepted_modalities
    )
    if remote_ok or location_matches(offer.location, preferences.accepted_locations):
        return 100
    return 0


def _salary_score(offer: Offer, preferences: Preferences) -> int:
    if not offer.salary_published:
        return 100 if preferences.missing_salary_does_not_penalize else 50
    published_min = (
        offer.salary_minimum
        if offer.salary_minimum is not None
        else offer.salary_maximum
    )
    published_max = (
        offer.salary_maximum
        if offer.salary_maximum is not None
        else offer.salary_minimum
    )
    accepted_min = preferences.salary_minimum
    accepted_max = preferences.salary_maximum
    if accepted_min is None and accepted_max is None:
        return 100
    low = accepted_min if accepted_min is not None else published_min
    high = accepted_max if accepted_max is not None else published_max
    if published_max is None or published_min is None:
        return 50
    if published_max < low:
        return 0
    if published_min > high:
        return 70
    if published_min >= low and published_max <= high:
        return 100
    return 70


def _company_confidence_score(offer: Offer, criteria: Criteria) -> int:
    if not criteria.trusted_companies and not criteria.untrusted_companies:
        return 50
    if in_list(offer.company, criteria.trusted_companies):
        return 100
    if in_list(offer.company, criteria.untrusted_companies):
        return 0
    return 50


def _size_score(offer: Offer, preferences: Preferences) -> int:
    if not preferences.preferred_sizes:
        return 50
    if offer.size is None or not offer.size.strip():
        return 50
    if in_list(offer.size, preferences.preferred_sizes):
        return 100
    return 0
