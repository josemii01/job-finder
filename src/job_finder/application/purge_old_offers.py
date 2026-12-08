from __future__ import annotations

from datetime import datetime, timedelta

from job_finder.application.semantic_memory import SemanticMemory


def purge_old_offers(
    memory: SemanticMemory,
    *,
    now: datetime,
    max_age_days: int = 30,
) -> int:
    cutoff = now - timedelta(days=max_age_days)
    removed = 0
    for record in memory.list_offer_records():
        if record.saved_at is None:
            continue
        if record.saved_at < cutoff:
            memory.delete_offer_record(record.memory_id)
            removed += 1
    return removed
