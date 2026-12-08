from pathlib import Path

import pytest

from job_finder.application.offer_state_store import OfferStatus
from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError
from job_finder.bootstrap.mark_offer import mark_offer
from job_finder.infrastructure.storage.offer_state import SqliteOfferStateStore


def test_mark_offer_persists_rejected(tmp_path: Path) -> None:
    (tmp_path / "data").mkdir()
    mark_offer("12345", "rechazado", project_root=tmp_path)
    store = SqliteOfferStateStore(tmp_path / "data" / "offer-state.sqlite")
    assert store.get_status("12345") == OfferStatus.REJECTED


def test_mark_offer_pendiente(tmp_path: Path) -> None:
    (tmp_path / "data").mkdir()
    mark_offer("99", "pendiente", project_root=tmp_path)
    store = SqliteOfferStateStore(tmp_path / "data" / "offer-state.sqlite")
    assert store.get_status("99") == OfferStatus.DEFERRED
    assert store.is_new("99") is True


def test_mark_offer_invalid_decision(tmp_path: Path) -> None:
    (tmp_path / "data").mkdir()
    with pytest.raises(DailyShortlistError) as exc_info:
        mark_offer("1", "visto", project_root=tmp_path)
    assert "invalid decision" in exc_info.value.message


def test_mark_offer_empty_id(tmp_path: Path) -> None:
    with pytest.raises(DailyShortlistError) as exc_info:
        mark_offer("  ", "aplicado", project_root=tmp_path)
    assert "empty" in exc_info.value.message
