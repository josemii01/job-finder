from pathlib import Path

from job_finder.bootstrap.shortlist_snapshots import save_shortlist_snapshots
from job_finder.domain.models import (
    FitScore,
    Offer,
    OfferSnapshot,
    ScoredOffer,
    Shortlist,
)
from job_finder.infrastructure.storage.offer_snapshot import FileOfferSnapshotStore


def test_file_offer_snapshot_store_roundtrip(tmp_path: Path) -> None:
    store = FileOfferSnapshotStore(tmp_path / "snapshots")
    snapshot = OfferSnapshot(
        id="42",
        title="Backend Dev",
        company="Acme",
        location="Remote",
        description="Python and APIs",
        url="https://www.linkedin.com/jobs/view/42",
    )
    store.save(snapshot)
    loaded = store.load("42")
    assert loaded == snapshot
    assert store.load("missing") is None


def test_save_shortlist_snapshots_writes_shortlist_items(tmp_path: Path) -> None:
    offer = Offer(
        id="99",
        title="Role",
        company="Co",
        location="Madrid",
        description="Long description",
    )
    score = FitScore(
        stack=10,
        seniority=10,
        modality_location=10,
        salary=10,
        company_confidence=10,
        size=10,
        total=60,
    )
    shortlist = Shortlist(items=(ScoredOffer(offer=offer, score=score),))
    save_shortlist_snapshots(shortlist, tmp_path)
    store = FileOfferSnapshotStore(tmp_path / "data" / "offer-snapshots")
    loaded = store.load("99")
    assert loaded is not None
    assert loaded.description == "Long description"
    assert "jobs/view/99" in loaded.url


def test_save_shortlist_snapshots_skips_empty_shortlist(tmp_path: Path) -> None:
    save_shortlist_snapshots(Shortlist(items=()), tmp_path)
    assert not (tmp_path / "data" / "offer-snapshots").exists()
