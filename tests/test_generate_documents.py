import importlib
from pathlib import Path

import pytest

from job_finder.application.generate_application_document import (
    create_generate_application_document,
)
from job_finder.bootstrap.generate_cover_letter import generate_cover_letter
from job_finder.bootstrap.generate_personalized_cv import generate_personalized_cv
from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError
from job_finder.domain.models import OfferSnapshot
from job_finder.infrastructure.storage.application_documents import (
    FileApplicationDocumentWriter,
)
from job_finder.infrastructure.storage.offer_snapshot import FileOfferSnapshotStore
from job_finder.infrastructure.storage.profile import FileProfileSource
from job_finder.infrastructure.storage.template_files import FileTemplateSource


class FakeLocalLlm:
    def __init__(self, content: str = "# Generado\n\nTexto") -> None:
        self._content = content
        self.calls = 0

    def complete(self, *, system: str, user: str, max_tokens: int | None = None) -> str:
        self.calls += 1
        return self._content


def _seed_project(tmp_path: Path) -> None:
    (tmp_path / "profile.md").write_text("# Perfil\n\nAda", encoding="utf-8")
    (tmp_path / "cover-letter.md").write_text(
        "# Plantilla carta\n\nHola",
        encoding="utf-8",
    )
    (tmp_path / "cv.md").write_text("# Plantilla cv\n\nExperiencia", encoding="utf-8")
    store = FileOfferSnapshotStore(tmp_path / "data" / "offer-snapshots")
    store.save(
        OfferSnapshot(
            id="7",
            title="Dev",
            company="Co",
            location="ES",
            description="Needs Python",
            url="https://www.linkedin.com/jobs/view/7",
        )
    )


def test_generate_cover_letter_writes_file(tmp_path: Path, monkeypatch) -> None:
    _seed_project(tmp_path)
    fake = FakeLocalLlm()
    monkeypatch.setenv("LOCAL_LLM_BASE_URL", "http://127.0.0.1:8080/v1")
    monkeypatch.setenv("LOCAL_LLM_MODEL", "test-model")
    cover_mod = importlib.import_module("job_finder.bootstrap.generate_cover_letter")
    monkeypatch.setattr(cover_mod, "OpenAiCompatibleLocalChat", lambda settings: fake)
    path = generate_cover_letter("7", project_root=tmp_path)
    assert path.name == "cover-letter.md"
    assert path.parent.name == "7"
    assert "Generado" in path.read_text(encoding="utf-8")
    assert fake.calls == 1


def test_generate_cv_writes_file(tmp_path: Path, monkeypatch) -> None:
    _seed_project(tmp_path)
    fake = FakeLocalLlm("# CV\n\nLista")
    monkeypatch.setenv("LOCAL_LLM_BASE_URL", "http://127.0.0.1:8080/v1")
    monkeypatch.setenv("LOCAL_LLM_MODEL", "test-model")
    cv_mod = importlib.import_module("job_finder.bootstrap.generate_personalized_cv")
    monkeypatch.setattr(cv_mod, "OpenAiCompatibleLocalChat", lambda settings: fake)
    path = generate_personalized_cv("7", project_root=tmp_path)
    assert path.name == "cv.md"
    assert "CV" in path.read_text(encoding="utf-8")


def test_generate_without_snapshot_does_not_call_llm(tmp_path: Path) -> None:
    _seed_project(tmp_path)
    fake = FakeLocalLlm()
    execute = create_generate_application_document(
        "cover_letter",
        template_source=FileTemplateSource(tmp_path),
        profile_source=FileProfileSource(tmp_path / "profile.md"),
        snapshot_store=FileOfferSnapshotStore(tmp_path / "data" / "offer-snapshots"),
        llm_client=fake,
        document_writer=FileApplicationDocumentWriter(
            tmp_path / "data" / "applications"
        ),
    )
    with pytest.raises(Exception) as exc_info:
        execute("missing")
    assert "snapshot" in str(exc_info.value).lower()
    assert fake.calls == 0


def test_bootstrap_requires_local_llm_env(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _seed_project(tmp_path)
    monkeypatch.delenv("LOCAL_LLM_BASE_URL", raising=False)
    monkeypatch.delenv("LOCAL_LLM_MODEL", raising=False)
    with pytest.raises(DailyShortlistError) as exc_info:
        generate_cover_letter("7", project_root=tmp_path)
    assert "LOCAL_LLM" in exc_info.value.message
