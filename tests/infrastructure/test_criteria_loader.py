from pathlib import Path

import pytest

from job_finder.infrastructure.storage.criteria import YamlCriteriaSource
from job_finder.shared.errors import DomainError
from job_finder.shared.project_paths import PROJECT_ROOT


def _write(path: Path, text: str) -> Path:
    path.write_text(text, encoding="utf-8")
    return path


LONG_MINIMAL = """
searches:
  - roles: [backend]
    locations: [Madrid]
    modality: remote
    posted_within: "f_TPR=r86400"
limits:
  max_searches: 1
  max_offers_opened: 10
  max_profiles_visited: 1
  fit_threshold: 70
preferences:
  desired_seniority: mid
  modality: remote
exclusions: {}
rubric:
  stack_fit: 30
  seniority: 15
  modality_and_location: 15
  salary: 15
  company_trust: 15
  company_size: 10
rules:
  missing_salary_does_not_penalize: true
accepted_languages: [es, en]
"""


def test_valid_example_template_loads(tmp_path: Path) -> None:
    example = (PROJECT_ROOT / "criteria.example.yaml").read_text(encoding="utf-8")
    path = _write(tmp_path / "criteria.yaml", example)
    criteria = YamlCriteriaSource(path).load()
    assert criteria.preferences.desired_seniority == "mid"
    assert criteria.preferences.accepted_languages == ("español", "inglés")
    assert criteria.weights.stack == 30
    assert criteria.limits.fit_threshold == 70
    assert len(criteria.searches) == 2
    assert criteria.searches[0].locations == ("España",)


def test_short_phase_three_yaml_rejected(tmp_path: Path) -> None:
    path = _write(
        tmp_path / "criteria.yaml",
        """
preferences:
  desired_seniority: mid
  accepted_languages: [es]
weights:
  stack: 30
  seniority: 20
  modality_location: 20
  salary: 10
  company_confidence: 10
  size: 10
""",
    )
    with pytest.raises(DomainError) as exc_info:
        YamlCriteriaSource(path).load()
    assert exc_info.value.field == "searches"


def test_missing_desired_seniority_names_field(tmp_path: Path) -> None:
    path = _write(
        tmp_path / "criteria.yaml",
        LONG_MINIMAL.replace("desired_seniority: mid\n", ""),
    )
    with pytest.raises(DomainError) as exc_info:
        YamlCriteriaSource(path).load()
    assert exc_info.value.field == "preferences.desired_seniority"


def test_rubric_not_summing_100_names_field(tmp_path: Path) -> None:
    path = _write(
        tmp_path / "criteria.yaml",
        LONG_MINIMAL.replace("stack_fit: 30", "stack_fit: 31"),
    )
    with pytest.raises(DomainError) as exc_info:
        YamlCriteriaSource(path).load()
    assert exc_info.value.field is not None
    assert "rubric" in (exc_info.value.field or "")


def test_multiple_locations_in_one_search_rejected(tmp_path: Path) -> None:
    path = _write(
        tmp_path / "criteria.yaml",
        LONG_MINIMAL.replace(
            "locations: [Madrid]",
            "locations: [Madrid, Barcelona]",
        ),
    )
    with pytest.raises(DomainError) as exc_info:
        YamlCriteriaSource(path).load()
    assert exc_info.value.field == "searches[0].locations"
