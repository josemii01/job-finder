from pathlib import Path

import pytest

from job_finder.infrastructure.storage.criteria import YamlCriteriaSource
from job_finder.shared.errors import DomainError
from job_finder.shared.project_paths import PROJECT_ROOT


def _write(path: Path, text: str) -> Path:
    path.write_text(text, encoding="utf-8")
    return path


def test_valid_example_template_loads(tmp_path: Path) -> None:
    example = (PROJECT_ROOT / "criteria.example.yaml").read_text(encoding="utf-8")
    path = _write(tmp_path / "criteria.yaml", example)
    criteria = YamlCriteriaSource(path).load()
    assert criteria.preferences.desired_seniority == "mid"
    assert criteria.preferences.accepted_languages == ("es", "en")
    assert criteria.weights.stack == 30


def test_missing_desired_seniority_names_field(tmp_path: Path) -> None:
    path = _write(
        tmp_path / "criteria.yaml",
        """
preferences:
  accepted_languages: [es]
  missing_salary_does_not_penalize: true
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
    assert exc_info.value.field == "preferences.desired_seniority"
    assert "desired_seniority" in exc_info.value.message


def test_missing_accepted_languages_does_not_load(tmp_path: Path) -> None:
    path = _write(
        tmp_path / "criteria.yaml",
        """
preferences:
  desired_seniority: mid
  missing_salary_does_not_penalize: true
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
    assert exc_info.value.field == "preferences.accepted_languages"


def test_weights_not_summing_100_names_field(tmp_path: Path) -> None:
    path = _write(
        tmp_path / "criteria.yaml",
        """
preferences:
  desired_seniority: mid
  accepted_languages: [es]
  missing_salary_does_not_penalize: true
weights:
  stack: 31
  seniority: 20
  modality_location: 20
  salary: 10
  company_confidence: 10
  size: 10
""",
    )
    with pytest.raises(DomainError) as exc_info:
        YamlCriteriaSource(path).load()
    assert exc_info.value.field is not None
    assert "weights" in (exc_info.value.field or "")
