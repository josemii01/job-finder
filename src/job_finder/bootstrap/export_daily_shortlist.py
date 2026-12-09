from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

from job_finder.bootstrap.list_daily_shortlist import (
    DailyShortlistError,
    DailyShortlistView,
)
from job_finder.infrastructure.storage.offer_state import SqliteOfferStateStore
from job_finder.infrastructure.storage.shortlist_export import (
    ShortlistMarkdownItem,
    write_shortlist_markdown,
)
from job_finder.shared.project_paths import PROJECT_ROOT


def _decision_for_export(store: SqliteOfferStateStore, offer_id: str) -> str:
    status = store.get_status(offer_id)
    if status is None:
        return "sin registro"
    return status.value


def export_daily_shortlist(
    view: DailyShortlistView,
    *,
    project_root: Path | None = None,
    now: Callable[[], datetime] | None = None,
) -> Path:
    root = project_root or PROJECT_ROOT
    clock = now or (lambda: datetime.now(UTC))
    date_iso = clock().astimezone(UTC).date().isoformat()
    path = root / "data" / f"shortlist-{date_iso}.md"
    state_db = root / "data" / "offer-state.sqlite"
    store = SqliteOfferStateStore(state_db)
    items = tuple(
        ShortlistMarkdownItem(
            title=item.title,
            company=item.company,
            total=item.total,
            url=item.url,
            offer_id=item.id,
            decision=_decision_for_export(store, item.id),
            location=item.location,
            notes=dict(item.notes),
            signals=item.signals,
        )
        for item in view.items
    )
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        write_shortlist_markdown(
            path,
            date_iso=date_iso,
            items=items,
            summary=view.summary,
        )
    except OSError:
        raise DailyShortlistError(
            f"could not write shortlist file: data/shortlist-{date_iso}.md"
        ) from None
    return path
