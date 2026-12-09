from __future__ import annotations

from pathlib import Path

from job_finder.application.generate_application_document import (
    create_generate_application_document,
)
from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError
from job_finder.bootstrap.local_llm_settings import load_local_llm_settings
from job_finder.infrastructure.ai.local_chat import OpenAiCompatibleLocalChat
from job_finder.infrastructure.storage.application_documents import (
    FileApplicationDocumentWriter,
)
from job_finder.infrastructure.storage.offer_snapshot import FileOfferSnapshotStore
from job_finder.infrastructure.storage.profile import FileProfileSource
from job_finder.infrastructure.storage.template_files import FileTemplateSource
from job_finder.shared.errors import DomainError
from job_finder.shared.project_paths import PROJECT_ROOT


def _domain_to_daily(exc: DomainError) -> DailyShortlistError:
    if exc.code == "snapshot.missing":
        return DailyShortlistError(exc.message)
    if exc.code == "template.missing":
        return DailyShortlistError(exc.message)
    if exc.code == "profile.missing":
        return DailyShortlistError("missing local file: profile.md")
    if exc.code in (
        "local_llm.request_failed",
        "local_llm.empty_response",
        "document.empty",
    ):
        return DailyShortlistError(exc.message)
    return DailyShortlistError(exc.message)


def generate_cover_letter(
    offer_id: str,
    *,
    project_root: Path | None = None,
) -> Path:
    root = project_root or PROJECT_ROOT
    settings = load_local_llm_settings()
    if settings is None:
        raise DailyShortlistError(
            "local LLM not configured: set LOCAL_LLM_BASE_URL and "
            "LOCAL_LLM_MODEL in .env"
        )
    execute = create_generate_application_document(
        "cover_letter",
        template_source=FileTemplateSource(root),
        profile_source=FileProfileSource(root / "profile.md"),
        snapshot_store=FileOfferSnapshotStore(root / "data" / "offer-snapshots"),
        llm_client=OpenAiCompatibleLocalChat(settings),
        document_writer=FileApplicationDocumentWriter(root / "data" / "applications"),
    )
    try:
        return execute(offer_id)
    except DomainError as exc:
        raise _domain_to_daily(exc) from exc
