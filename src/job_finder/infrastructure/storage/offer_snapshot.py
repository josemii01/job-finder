from __future__ import annotations

import json
from pathlib import Path

from job_finder.domain.models import OfferSnapshot


class FileOfferSnapshotStore:
    def __init__(self, directory: Path) -> None:
        self._directory = directory

    def save(self, snapshot: OfferSnapshot) -> None:
        self._directory.mkdir(parents=True, exist_ok=True)
        path = self._directory / f"{snapshot.id}.json"
        path.write_text(
            json.dumps(snapshot.model_dump(), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def load(self, offer_id: str) -> OfferSnapshot | None:
        path = self._directory / f"{offer_id}.json"
        if not path.is_file():
            return None
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return None
        if not isinstance(payload, dict):
            return None
        return OfferSnapshot.model_validate(payload)
