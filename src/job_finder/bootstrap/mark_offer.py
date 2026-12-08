from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from job_finder.application.offer_state_store import OfferStatus
from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError
from job_finder.infrastructure.storage.offer_state import SqliteOfferStateStore
from job_finder.shared.project_paths import PROJECT_ROOT

_MARKABLE = frozenset(
    {
        OfferStatus.REJECTED.value,
        OfferStatus.APPLIED.value,
        OfferStatus.DEFERRED.value,
    }
)


def mark_offer(
    offer_id: str,
    decision: str,
    *,
    project_root: Path | None = None,
) -> None:
    normalized_id = offer_id.strip()
    if not normalized_id:
        raise DailyShortlistError("offer id cannot be empty")
    normalized_decision = decision.strip().casefold()
    if normalized_decision not in _MARKABLE:
        raise DailyShortlistError(
            "invalid decision: use rechazado, aplicado or pendiente"
        )
    status = OfferStatus(normalized_decision)
    root = project_root or PROJECT_ROOT
    store = SqliteOfferStateStore(root / "data" / "offer-state.sqlite")
    store.mark(normalized_id, status, at=datetime.now(UTC))
