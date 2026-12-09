from datetime import UTC, datetime
from pathlib import Path

from job_finder.application.offer_state_store import OfferStatus
from job_finder.bootstrap.export_daily_shortlist import export_daily_shortlist
from job_finder.bootstrap.list_daily_shortlist import (
    DailyShortlistView,
    ShortlistItemView,
)
from job_finder.bootstrap.mark_offer import mark_offer
from job_finder.infrastructure.storage.offer_state import SqliteOfferStateStore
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
                offer_id="1",
                decision="pendiente",
                location="Madrid",
                notes={"rol": 20, "stack": 15},
                signals=("python", "remoto"),
            ),
        ),
        summary="Pasada: 1 en shortlist.",
    )
    text = path.read_text(encoding="utf-8")
    assert "# Shortlist 2026-12-08" in text
    assert "### 1. Dev" in text
    assert "Empresa: Acme" in text
    assert "Ubicación: Madrid" in text
    assert "Total: 72" in text
    assert "Id: 1" in text
    assert "Decisión: pendiente" in text
    assert "rol: 20" in text
    assert "stack: 15" in text
    assert "python, remoto" in text
    assert "jobs/view/1" in text


def test_write_shortlist_markdown_omits_empty_location(tmp_path: Path) -> None:
    path = tmp_path / "out.md"
    write_shortlist_markdown(
        path,
        date_iso="2026-12-08",
        items=(
            ShortlistMarkdownItem(
                title="Dev",
                company="Acme",
                total=50,
                url="https://www.linkedin.com/jobs/view/2",
                offer_id="2",
                decision="visto",
                location="",
            ),
        ),
    )
    text = path.read_text(encoding="utf-8")
    assert "Ubicación:" not in text
    assert "Subnotas: ninguna" in text
    assert "Señales: ninguna" in text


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

    store = SqliteOfferStateStore(tmp_path / "data" / "offer-state.sqlite")
    store.mark(
        "9",
        OfferStatus.SEEN,
        at=datetime(2026, 12, 8, 14, 0, tzinfo=UTC),
    )
    mark_offer("9", "rechazado", project_root=tmp_path)

    view2 = DailyShortlistView(
        items=(
            ShortlistItemView(
                id="9",
                url="https://www.linkedin.com/jobs/view/9",
                title="Role",
                company="Co",
                location="Remote",
                total=80,
                notes={"fit": 40},
                signals=("go",),
            ),
        ),
        message="",
        summary="Pasada: 1 en shortlist.",
    )
    export_daily_shortlist(view2, project_root=tmp_path, now=lambda: fixed)
    second = path.read_text(encoding="utf-8")
    assert "### 1. Role" in second
    assert "Id: 9" in second
    assert "Decisión: rechazado" in second
    assert "Ubicación: Remote" in second
    assert "fit: 40" in second
    assert "go" in second
    assert "jobs/view/9" in second
