from __future__ import annotations

import os
from datetime import UTC, datetime
from functools import wraps
from typing import Any, Callable, TypeVar
from urllib.parse import urlparse

from job_finder.application.ai_settings import AiSettings
from job_finder.application.semantic_memory import OfferMemoryRecord
from job_finder.shared.errors import DomainError

USER_ID = "job_finder"
AGENT_PROFILE = "profile"
AGENT_OFFERS = "offers"
RECORD_TYPE = "record_type"
RECORD_PROFILE = "profile"
RECORD_OFFER = "offer"

EMBEDDING_MODEL = "text-embedding-3-small"
MEMORY_API_ERROR = DomainError(
    kind="TECHNICAL",
    code="memory.api_error",
    message="semantic memory request failed",
)

F = TypeVar("F", bound=Callable[..., Any])


def _parse_qdrant_host_port(url: str) -> tuple[str, int]:
    parsed = urlparse(url)
    host = parsed.hostname or "127.0.0.1"
    port = parsed.port or 6333
    return host, port


def _iso_datetime(value: datetime) -> str:
    instant = value.astimezone(UTC).replace(microsecond=0)
    return instant.isoformat().replace("+00:00", "Z")


def _parse_saved_at(raw: object) -> datetime | None:
    if raw is None or raw == "":
        return None
    if not isinstance(raw, str):
        return None
    text = raw.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(text)
    except ValueError:
        return None


def _wrap_memory_api(method: F) -> F:
    @wraps(method)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        try:
            return method(*args, **kwargs)
        except DomainError:
            raise
        except Exception:
            raise MEMORY_API_ERROR from None

    return wrapper  # type: ignore[return-value]


class Mem0SemanticMemory:
    def __init__(self, settings: AiSettings) -> None:
        os.environ.setdefault("MEM0_TELEMETRY", "False")
        from mem0 import Memory
        from mem0.configs.base import MemoryConfig

        host, port = _parse_qdrant_host_port(settings.qdrant_url)
        config = MemoryConfig(
            vector_store={
                "provider": "qdrant",
                "config": {
                    "host": host,
                    "port": port,
                    "collection_name": settings.collection,
                },
            },
            embedder={
                "provider": "openai",
                "config": {
                    "model": EMBEDDING_MODEL,
                    "api_key": settings.openai_api_key,
                },
            },
            llm={
                "provider": "openai",
                "config": {
                    "model": "gpt-4o-mini",
                    "api_key": settings.openai_api_key,
                    "temperature": 0,
                },
            },
        )
        self._memory = Memory(config=config)

    @_wrap_memory_api
    def save_profile(self, text: str) -> None:
        self._replace_agent_memories(
            agent_id=AGENT_PROFILE,
            metadata={RECORD_TYPE: RECORD_PROFILE},
            content=text,
        )

    @_wrap_memory_api
    def save_evaluated_offer(
        self,
        *,
        offer_id: str,
        title: str,
        description: str,
        saved_at: datetime,
        company: str = "",
        total: int = 0,
    ) -> None:
        embed_text = _offer_embed_text(title, description)
        self._remove_offers_with_id(offer_id)
        metadata = {
            RECORD_TYPE: RECORD_OFFER,
            "offer_id": offer_id,
            "saved_at": _iso_datetime(saved_at),
            "company": company,
            "total": total,
        }
        self._memory.add(
            embed_text,
            user_id=USER_ID,
            agent_id=AGENT_OFFERS,
            metadata=metadata,
            infer=False,
        )

    @_wrap_memory_api
    def list_offer_records(self) -> tuple[OfferMemoryRecord, ...]:
        rows = self._memory.get_all(
            filters={"user_id": USER_ID, "agent_id": AGENT_OFFERS},
            top_k=10_000,
        )
        records: list[OfferMemoryRecord] = []
        for item in rows.get("results", ()):
            meta = _flatten_metadata(item)
            if meta.get(RECORD_TYPE) != RECORD_OFFER:
                continue
            offer_id = meta.get("offer_id")
            if not isinstance(offer_id, str) or not offer_id:
                continue
            memory_id = item.get("id")
            if not isinstance(memory_id, str):
                continue
            company = meta.get("company", "")
            total_raw = meta.get("total", 0)
            total = int(total_raw) if isinstance(total_raw, (int, float)) else 0
            records.append(
                OfferMemoryRecord(
                    memory_id=memory_id,
                    offer_id=offer_id,
                    saved_at=_parse_saved_at(meta.get("saved_at")),
                    company=str(company) if company is not None else "",
                    total=total,
                )
            )
        return tuple(records)

    @_wrap_memory_api
    def delete_offer_record(self, memory_id: str) -> None:
        self._memory.delete(memory_id)

    def _replace_agent_memories(
        self, *, agent_id: str, metadata: dict[str, Any], content: str
    ) -> None:
        existing = self._memory.get_all(
            filters={"user_id": USER_ID, "agent_id": agent_id},
            top_k=10_000,
        )
        for item in existing.get("results", ()):
            mem_id = item.get("id")
            if isinstance(mem_id, str):
                self._memory.delete(mem_id)
        self._memory.add(
            content,
            user_id=USER_ID,
            agent_id=agent_id,
            metadata=metadata,
            infer=False,
        )

    def _remove_offers_with_id(self, offer_id: str) -> None:
        for record in self.list_offer_records():
            if record.offer_id == offer_id:
                self._memory.delete(record.memory_id)


def _offer_embed_text(title: str, description: str) -> str:
    description = description.strip()
    if description:
        return f"{title.strip()}\n\n{description}"
    return title.strip()


def _flatten_metadata(item: dict[str, Any]) -> dict[str, Any]:
    meta = dict(item.get("metadata") or {})
    for key in (RECORD_TYPE, "offer_id", "saved_at", "company", "total"):
        if key in item and key not in meta:
            meta[key] = item[key]
    return meta


def create_mem0_semantic_memory(settings: AiSettings) -> Mem0SemanticMemory:
    return Mem0SemanticMemory(settings)
