from datetime import UTC, datetime, timedelta

from job_finder.application.purge_old_offers import purge_old_offers
from job_finder.application.semantic_memory import OfferMemoryRecord, SemanticMemory


class FakeSemanticMemory:
    def __init__(self, records: list[OfferMemoryRecord]) -> None:
        self._records = {record.memory_id: record for record in records}
        self.profile_writes = 0
        self.deleted: list[str] = []

    def save_profile(self, text: str) -> None:
        self.profile_writes += 1

    def save_evaluated_offer(self, **kwargs: object) -> None:
        raise AssertionError("not used in purge tests")

    def list_offer_records(self) -> tuple[OfferMemoryRecord, ...]:
        return tuple(self._records.values())

    def delete_offer_record(self, memory_id: str) -> None:
        self.deleted.append(memory_id)
        self._records.pop(memory_id, None)


def test_purge_removes_only_expired_offers() -> None:
    now = datetime(2026, 1, 31, tzinfo=UTC)
    fresh = now - timedelta(days=10)
    stale = now - timedelta(days=31)
    memory: SemanticMemory = FakeSemanticMemory(
        [
            OfferMemoryRecord("m1", "o1", stale, company="A", total=50),
            OfferMemoryRecord("m2", "o2", fresh, company="B", total=60),
            OfferMemoryRecord("m3", "o3", None, company="C", total=70),
        ]
    )

    removed = purge_old_offers(memory, now=now, max_age_days=30)

    assert removed == 1
    assert memory.deleted == ["m1"]  # type: ignore[attr-defined]
    assert memory.profile_writes == 0  # type: ignore[attr-defined]


def test_purge_leaves_profile_untouched() -> None:
    now = datetime(2026, 1, 31, tzinfo=UTC)
    memory: SemanticMemory = FakeSemanticMemory([])
    removed = purge_old_offers(memory, now=now)
    assert removed == 0
    assert memory.deleted == []  # type: ignore[attr-defined]
