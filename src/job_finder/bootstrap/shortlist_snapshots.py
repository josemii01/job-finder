from __future__ import annotations

from pathlib import Path

from job_finder.domain.models import OfferSnapshot, Shortlist
from job_finder.infrastructure.storage.offer_snapshot import FileOfferSnapshotStore

LINKEDIN_JOB_VIEW_URL = "https://www.linkedin.com/jobs/view/{offer_id}"


def save_shortlist_snapshots(shortlist: Shortlist, project_root: Path) -> None:
    if not shortlist.items:
        return
    store = FileOfferSnapshotStore(project_root / "data" / "offer-snapshots")
    for scored in shortlist.items:
        offer = scored.offer
        snapshot = OfferSnapshot(
            id=offer.id,
            title=offer.title,
            company=offer.company,
            location=offer.location,
            description=offer.description,
            url=LINKEDIN_JOB_VIEW_URL.format(offer_id=offer.id),
        )
        store.save(snapshot)
