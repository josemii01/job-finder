from __future__ import annotations

from datetime import UTC, datetime

from job_finder.application.purge_old_offers import purge_old_offers as purge_use_case
from job_finder.bootstrap.ai_settings import load_ai_settings_from_environ
from job_finder.bootstrap.list_daily_shortlist import TECHNICAL_ERROR_MESSAGE
from job_finder.bootstrap.semantic_memory import try_create_semantic_memory
from job_finder.shared.errors import DomainError


class PurgeOldOffersError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


def purge_old_offers(*, max_age_days: int = 30) -> int:
    settings = load_ai_settings_from_environ()
    if settings is None:
        raise PurgeOldOffersError(
            "semantic memory is not configured: set OPENAI_API_KEY and run Qdrant"
        )
    memory = try_create_semantic_memory(settings)
    if memory is None:
        raise PurgeOldOffersError(TECHNICAL_ERROR_MESSAGE)
    try:
        return purge_use_case(memory, now=datetime.now(UTC), max_age_days=max_age_days)
    except DomainError:
        raise PurgeOldOffersError(TECHNICAL_ERROR_MESSAGE) from None
