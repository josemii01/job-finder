from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

from job_finder.bootstrap.list_daily_shortlist import (
    DailyShortlistError,
    DailyShortlistView,
)
from job_finder.infrastructure.storage.shortlist_export import (
    ShortlistMarkdownItem,
    write_shortlist_markdown,
)
from job_finder.shared.project_paths import PROJECT_ROOT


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
    items = tuple(
        ShortlistMarkdownItem(
            title=item.title,
            company=item.company,
            total=item.total,
            url=item.url,
            offer_id=item.id,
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
