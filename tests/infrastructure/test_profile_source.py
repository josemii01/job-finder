from pathlib import Path

import pytest

from job_finder.infrastructure.storage.profile import FileProfileSource
from job_finder.shared.errors import DomainError
from job_finder.shared.project_paths import PROJECT_ROOT


def test_valid_example_profile_loads(tmp_path: Path) -> None:
    example = (PROJECT_ROOT / "profile.example.md").read_text(encoding="utf-8")
    path = tmp_path / "profile.md"
    path.write_text(example, encoding="utf-8")
    text = FileProfileSource(path).load()
    assert "Ada Ejemplo" in text


def test_missing_profile_includes_path(tmp_path: Path) -> None:
    path = tmp_path / "profile.md"
    with pytest.raises(DomainError) as exc_info:
        FileProfileSource(path).load()
    assert exc_info.value.path == str(path)
    assert str(path) in exc_info.value.message


def test_empty_profile_includes_path(tmp_path: Path) -> None:
    path = tmp_path / "profile.md"
    path.write_text("   \n", encoding="utf-8")
    with pytest.raises(DomainError) as exc_info:
        FileProfileSource(path).load()
    assert str(path) in exc_info.value.message
    assert "secret" not in exc_info.value.message.lower()
