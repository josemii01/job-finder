from datetime import UTC, datetime
from pathlib import Path

from job_finder.bootstrap.export_daily_shortlist import export_daily_shortlist
from job_finder.bootstrap.list_daily_shortlist import (
    DailyShortlistView,
    ShortlistItemView,
)
from job_finder.infrastructure.storage.shortlist_export import (
    ShortlistMarkdownItem,
    write_shortlist_markdown,
)


def test_write_shortlist_markdown_with_items(tmp_path: Path) -> None:
    path = tmp_path / "out.md"
    write_shortlist_markdown(
        path,
        date_iso="2026-12-08",
        items=(
            ShortlistMarkdownItem(
                title="Dev",
                company="Acme",
                total=72,
                url="https://www.linkedin.com/jobs/view/1",
            ),
        ),
        summary="Pasada: 1 en shortlist.",
    )
    text = path.read_text(encoding="utf-8")
    assert "# Shortlist 2026-12-08" in text
    assert "**Dev**" in text
    assert "Acme" in text
    assert "72" in text
    assert "jobs/view/1" in text


def test_export_daily_shortlist_overwrites_same_day(tmp_path: Path) -> None:
    view = DailyShortlistView(
        items=(),
        message="sin ofertas",
        summary="Pasada: 0 abiertas.",
    )
    fixed = datetime(2026, 12, 8, 15, 0, tzinfo=UTC)
    path = export_daily_shortlist(view, project_root=tmp_path, now=lambda: fixed)
    assert path.name == "shortlist-2026-12-08.md"
    first = path.read_text(encoding="utf-8")
    assert "Sin ofertas" in first

    view2 = DailyShortlistView(
        items=(
            ShortlistItemView(
                id="9",
                url="https://www.linkedin.com/jobs/view/9",
                title="Role",
                company="Co",
                location="",
                total=80,
                notes={},
            ),
        ),
        message="",
        summary="Pasada: 1 en shortlist.",
    )
    export_daily_shortlist(view2, project_root=tmp_path, now=lambda: fixed)
    second = path.read_text(encoding="utf-8")
    assert "Role" in second
    assert "jobs/view/9" in second