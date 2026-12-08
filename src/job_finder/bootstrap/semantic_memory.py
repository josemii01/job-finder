from __future__ import annotations

from job_finder.application.ai_settings import AiSettings
from job_finder.application.semantic_memory import SemanticMemory


def try_create_semantic_memory(settings: AiSettings) -> SemanticMemory | None:
    try:
        from job_finder.infrastructure.ai.semantic_memory import (
            create_mem0_semantic_memory,
        )

        return create_mem0_semantic_memory(settings)
    except Exception:
        return None
