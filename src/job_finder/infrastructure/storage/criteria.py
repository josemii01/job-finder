from pathlib import Path
from typing import Any

import yaml
from pydantic import ValidationError

from job_finder.domain.models import (
    Criteria,
    Exclusions,
    Limits,
    Preferences,
    SearchStep,
    Weights,
)
from job_finder.shared.errors import DomainError, validation_error

RUBRIC_TO_WEIGHTS: dict[str, str] = {
    "stack_fit": "stack",
    "seniority": "seniority",
    "modality_and_location": "modality_location",
    "salary": "salary",
    "company_trust": "company_confidence",
    "company_size": "size",
}


class YamlCriteriaSource:
    def __init__(self, path: Path) -> None:
        self._path = path

    def load(self) -> Criteria:
        if not self._path.exists():
            raise validation_error(
                code="criteria.missing",
                message=f"criteria file missing: {self._path}",
                field="path",
            )
        try:
            raw = yaml.safe_load(self._path.read_text(encoding="utf-8"))
        except OSError as exc:
            raise validation_error(
                code="criteria.unreadable",
                message=f"criteria file unreadable: {self._path}",
                field="path",
            ) from exc
        except yaml.YAMLError as exc:
            raise validation_error(
                code="criteria.invalid_yaml",
                message=f"criteria yaml invalid: {self._path}",
                field="path",
            ) from exc
        if not isinstance(raw, dict):
            raise validation_error(
                code="criteria.invalid",
                message="criteria root must be a mapping",
                field="root",
            )
        return _to_criteria(raw)


def _to_criteria(raw: dict[str, Any]) -> Criteria:
    searches_raw = raw.get("searches")
    if searches_raw is None:
        raise validation_error(
            code="criteria.searches.missing",
            message="missing field: searches (migrate from short phase-03 yaml)",
            field="searches",
        )
    limits_raw = raw.get("limits")
    if limits_raw is None:
        raise validation_error(
            code="criteria.limits.missing",
            message="missing field: limits",
            field="limits",
        )
    preferences_raw = raw.get("preferences")
    if preferences_raw is None:
        raise validation_error(
            code="criteria.preferences.missing",
            message="missing field: preferences",
            field="preferences",
        )
    rules_raw = raw.get("rules")
    if rules_raw is None:
        raise validation_error(
            code="criteria.rules.missing",
            message="missing field: rules",
            field="rules",
        )
    if not isinstance(rules_raw, dict):
        raise validation_error(
            code="criteria.rules.invalid",
            message="rules must be a mapping",
            field="rules",
        )
    if "accepted_languages" not in raw:
        raise validation_error(
            code="criteria.accepted_languages.missing",
            message="missing field: accepted_languages",
            field="accepted_languages",
        )
    exclusions = _exclusions(raw.get("exclusions"))
    try:
        weights = _weights_from_rubric(raw.get("rubric"))
        preferences = _preferences(
            preferences_raw, rules_raw, raw["accepted_languages"]
        )
        limits = _limits(limits_raw)
        searches = _searches(searches_raw)
        return Criteria(
            searches=searches,
            limits=limits,
            preferences=preferences,
            weights=weights,
            exclusions=exclusions,
            trusted_companies=_as_str_tuple(raw.get("trusted_companies", ())),
            untrusted_companies=_as_str_tuple(raw.get("untrusted_companies", ())),
        )
    except (TypeError, ValueError) as exc:
        raise validation_error(
            code="criteria.invalid",
            message="criteria values invalid",
            field=None,
        ) from exc


def _searches(raw: Any) -> tuple[SearchStep, ...]:
    if not isinstance(raw, list) or not raw:
        raise validation_error(
            code="criteria.searches.invalid",
            message="searches must be a non-empty list",
            field="searches",
        )
    steps: list[SearchStep] = []
    for index, item in enumerate(raw):
        prefix = f"searches[{index}]"
        if not isinstance(item, dict):
            raise validation_error(
                code="criteria.searches.invalid",
                message=f"{prefix} must be a mapping",
                field=prefix,
            )
        locations = _as_str_tuple(item.get("locations"))
        if len(locations) != 1:
            raise validation_error(
                code="criteria.searches.locations.invalid",
                message=f"{prefix}.locations must contain exactly one location",
                field=f"{prefix}.locations",
            )
        roles = _as_str_tuple(item.get("roles"))
        if not roles:
            raise validation_error(
                code="criteria.searches.roles.missing",
                message=f"missing field: {prefix}.roles",
                field=f"{prefix}.roles",
            )
        modality = _modality_tuple(item.get("modality"))
        posted = item.get("posted_within")
        if not isinstance(posted, str) or not posted.strip():
            raise validation_error(
                code="criteria.searches.posted_within.missing",
                message=f"missing field: {prefix}.posted_within",
                field=f"{prefix}.posted_within",
            )
        try:
            steps.append(
                SearchStep(
                    roles=roles,
                    locations=locations,
                    modality=modality,
                    posted_within=posted.strip(),
                )
            )
        except ValidationError as exc:
            field = _prefixed_field(prefix, exc) or prefix
            raise validation_error(
                code=f"criteria.{field}.invalid",
                message=f"invalid field: {field}",
                field=field,
            ) from exc
    return tuple(steps)


def _limits(raw: Any) -> Limits:
    if not isinstance(raw, dict):
        raise validation_error(
            code="criteria.limits.invalid",
            message="limits must be a mapping",
            field="limits",
        )
    try:
        return Limits(
            max_searches=int(raw["max_searches"]),
            max_offers_opened=int(raw["max_offers_opened"]),
            max_profiles_visited=int(raw["max_profiles_visited"]),
            fit_threshold=int(raw["fit_threshold"]),
        )
    except KeyError as exc:
        key = str(exc.args[0])
        raise validation_error(
            code=f"criteria.limits.{key}.missing",
            message=f"missing field: limits.{key}",
            field=f"limits.{key}",
        ) from exc
    except (TypeError, ValueError, ValidationError) as exc:
        raise validation_error(
            code="criteria.limits.invalid",
            message="invalid field: limits",
            field="limits",
        ) from exc


def _weights_from_rubric(raw: Any) -> Weights:
    if not isinstance(raw, dict):
        raise validation_error(
            code="criteria.rubric.invalid",
            message="rubric must be a mapping",
            field="rubric",
        )
    weights_data: dict[str, int] = {}
    for rubric_key, weight_key in RUBRIC_TO_WEIGHTS.items():
        if rubric_key not in raw:
            raise validation_error(
                code=f"criteria.rubric.{rubric_key}.missing",
                message=f"missing field: rubric.{rubric_key}",
                field=f"rubric.{rubric_key}",
            )
        weights_data[weight_key] = int(raw[rubric_key])
    try:
        return Weights(**weights_data)
    except ValidationError as exc:
        field = _prefixed_field("rubric", exc) or "rubric"
        raise validation_error(
            code=f"criteria.{field}.invalid",
            message=f"invalid field: {field}",
            field=field,
        ) from exc


def _preferences(
    preferences_raw: Any,
    rules_raw: dict[str, Any],
    accepted_languages_raw: Any,
) -> Preferences:
    if not isinstance(preferences_raw, dict):
        raise validation_error(
            code="criteria.preferences.invalid",
            message="preferences must be a mapping",
            field="preferences",
        )
    if "desired_seniority" not in preferences_raw:
        raise validation_error(
            code="criteria.preferences.desired_seniority.missing",
            message="missing field: preferences.desired_seniority",
            field="preferences.desired_seniority",
        )
    salary_raw = preferences_raw.get("salary")
    salary_minimum: int | None = None
    salary_maximum: int | None = None
    if isinstance(salary_raw, dict):
        if "minimum" in salary_raw:
            salary_minimum = int(salary_raw["minimum"])
        if "desired" in salary_raw:
            salary_maximum = int(salary_raw["desired"])
    try:
        return Preferences(
            desired_seniority=str(preferences_raw["desired_seniority"]),
            accepted_languages=_as_str_tuple(accepted_languages_raw),
            missing_salary_does_not_penalize=bool(
                rules_raw.get("missing_salary_does_not_penalize", True)
            ),
            accepted_modalities=_modality_tuple(preferences_raw.get("modality")),
            accepted_locations=_as_str_tuple(preferences_raw.get("locations", ())),
            salary_minimum=salary_minimum,
            salary_maximum=salary_maximum,
            preferred_sizes=_company_size_to_sizes(preferences_raw.get("company_size")),
            required_technologies=_as_str_tuple(
                preferences_raw.get("required_technologies", ())
            ),
        )
    except ValidationError as exc:
        field = _prefixed_field("preferences", exc)
        raise validation_error(
            code=f"criteria.{field}.invalid",
            message=f"invalid field: {field}",
            field=field,
        ) from exc


def _exclusions(raw: Any) -> Exclusions:
    if raw is None:
        return Exclusions()
    if not isinstance(raw, dict):
        raise validation_error(
            code="criteria.exclusions.invalid",
            message="exclusions must be a mapping",
            field="exclusions",
        )
    return Exclusions(
        title_terms=_as_str_tuple(raw.get("title_words", ())),
        description_terms=_as_str_tuple(raw.get("description_words", ())),
        technologies=_as_str_tuple(raw.get("technologies", ())),
        languages=_as_str_tuple(raw.get("required_languages", ())),
        seniorities=_as_str_tuple(raw.get("seniority", ())),
        companies=_as_str_tuple(raw.get("companies", ())),
        sectors=_as_str_tuple(raw.get("sectors", ())),
        contract_types=_as_str_tuple(raw.get("contract_types", ())),
    )


def _modality_tuple(value: Any) -> tuple[str, ...]:
    if value is None:
        return ()
    if isinstance(value, str):
        return (value,)
    return _as_str_tuple(value)


def _company_size_to_sizes(value: Any) -> tuple[str, ...]:
    if not value:
        return ()
    if not isinstance(value, list):
        return ()
    sizes: list[str] = []
    for item in value:
        if not isinstance(item, dict):
            continue
        minimum = item.get("minimum")
        maximum = item.get("maximum")
        if minimum is not None and maximum is not None:
            sizes.append(f"{int(minimum)}-{int(maximum)}")
    return tuple(sizes)


def _as_str_tuple(value: Any) -> tuple[str, ...]:
    if value is None:
        return ()
    if isinstance(value, str):
        return (value,)
    return tuple(str(item) for item in value)


def _prefixed_field(prefix: str, exc: ValidationError) -> str:
    errors = exc.errors()
    if not errors:
        return prefix
    loc = errors[0].get("loc", ())
    if not loc:
        return prefix
    return f"{prefix}." + ".".join(str(part) for part in loc)


__all__ = ["YamlCriteriaSource", "DomainError"]
