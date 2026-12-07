from datetime import UTC, datetime
from pathlib import Path

from job_finder.application.offer_state_store import OfferStatus
from job_finder.infrastructure.storage.offer_state import SqliteOfferStateStore


def test_mark_seen_then_not_new_creates_sqlite(tmp_path: Path) -> None:
    db = tmp_path / "offer-state.sqlite"
    assert not db.exists()
    store = SqliteOfferStateStore(db)
    at = datetime(2026, 12, 7, 12, 0, tzinfo=UTC)
    store.mark("offer-1", OfferStatus.SEEN, at=at)
    assert db.exists()
    assert store.is_new("offer-1") is False
    assert store.get_status("offer-1") == OfferStatus.SEEN
    assert store.is_new("offer-2") is True


def test_absent_sqlite_treats_ids_as_new(tmp_path: Path) -> None:
    store = SqliteOfferStateStore(tmp_path / "missing.sqlite")
    assert store.is_new("any") is True
