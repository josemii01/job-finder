import sqlite3
from datetime import UTC, datetime
from pathlib import Path

from job_finder.application.offer_state_store import OfferStatus

_CREATE = """
CREATE TABLE IF NOT EXISTS offer_state (
    id TEXT PRIMARY KEY,
    status TEXT NOT NULL,
    marked_at TEXT NOT NULL
)
"""


class SqliteOfferStateStore:
    def __init__(self, path: Path) -> None:
        self._path = path

    def mark(self, offer_id: str, status: OfferStatus, *, at: datetime) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        stamped = (
            at.astimezone(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")
        )
        with sqlite3.connect(self._path) as conn:
            conn.execute(_CREATE)
            conn.execute(
                """
                INSERT INTO offer_state (id, status, marked_at)
                VALUES (?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    status = excluded.status,
                    marked_at = excluded.marked_at
                """,
                (offer_id, status.value, stamped),
            )
            conn.commit()

    def is_new(self, offer_id: str) -> bool:
        status = self.get_status(offer_id)
        return status is None or status is OfferStatus.DEFERRED

    def get_status(self, offer_id: str) -> OfferStatus | None:
        if not self._path.exists():
            return None
        with sqlite3.connect(self._path) as conn:
            conn.execute(_CREATE)
            row = conn.execute(
                "SELECT status FROM offer_state WHERE id = ?",
                (offer_id,),
            ).fetchone()
        if row is None:
            return None
        return OfferStatus(row[0])
