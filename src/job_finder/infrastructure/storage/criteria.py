from pathlib import Path
from typing import Any

import yaml
from pydantic import ValidationError

from job_finder.domain.models import Criteria, Exclusions, Preferences, Weights
from job_finder.shared.errors import DomainError, validation_error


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
    preferences_raw = raw.get("preferences")
    if preferences_raw is None:
        raise validation_error(
            code="criteria.preferences.missing",
            message="missing field: preferences",
            field="preferences",
        )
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
    if "accepted_languages" not in preferences_raw:
        raise validation_error(
            code="criteria.preferences.accepted_languages.missing",
            message="missing field: preferences.accepted_languages",
            field="preferences.accepted_languages",
        )
    weights_raw = raw.get("weights")
    if weights_raw is None:
        raise validation_error(
            code="criteria.weights.missing",
            message="missing field: weights",
            field="weights",
        )
    preferences = _preferences(preferences_raw)
    weights = _weights(weights_raw)
    exclusions = _exclusions(raw.get("exclusions"))
    try:
        return Criteria(
            preferences=preferences,
            weights=weights,
            exclusions=exclusions,
            trusted_companies=_as_str_tuple(raw.get("trusted_companies", ())),
            untrusted_companies=_as_str_tuple(raw.get("untrusted_companies", ())),
            shortlist_threshold=int(raw.get("shortlist_threshold", 0)),
        )
    except (TypeError, ValueError) as exc:
        raise validation_error(
            code="criteria.invalid",
            message="criteria values invalid",
            field=None,
        ) from exc


def _preferences(preferences_raw: dict[str, Any]) -> Preferences:
    try:
        return Preferences(
            desired_seniority=str(preferences_raw["desired_seniority"]),
            accepted_languages=_as_str_tuple(preferences_raw["accepted_languages"]),
            missing_salary_does_not_penalize=bool(
                preferences_raw.get("missing_salary_does_not_penalize", True)
            ),
            accepted_modalities=_as_str_tuple(
                preferences_raw.get("accepted_modalities", ())
            ),
            accepted_locations=_as_str_tuple(
                preferences_raw.get("accepted_locations", ())
            ),
            salary_minimum=preferences_raw.get("salary_minimum"),
            salary_maximum=preferences_raw.get("salary_maximum"),
            preferred_sizes=_as_str_tuple(preferences_raw.get("preferred_sizes", ())),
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


def _weights(weights_raw: Any) -> Weights:
    if not isinstance(weights_raw, dict):
        raise validation_error(
            code="criteria.weights.invalid",
            message="weights must be a mapping",
            field="weights",
        )
    try:
        return Weights(**weights_raw)
    except ValidationError as exc:
        field = _prefixed_field("weights", exc) or "weights"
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
        title_terms=_as_str_tuple(raw.get("title_terms", ())),
        description_terms=_as_str_tuple(raw.get("description_terms", ())),
        technologies=_as_str_tuple(raw.get("technologies", ())),
        languages=_as_str_tuple(raw.get("languages", ())),
        seniorities=_as_str_tuple(raw.get("seniorities", ())),
        companies=_as_str_tuple(raw.get("companies", ())),
        sectors=_as_str_tuple(raw.get("sectors", ())),
        contract_types=_as_str_tuple(raw.get("contract_types", ())),
    )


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


# Re-export for callers that catch DomainError
__all__ = ["YamlCriteriaSource", "DomainError"]
