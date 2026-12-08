from __future__ import annotations

import os

from job_finder.application.ai_settings import AiSettings


def load_ai_settings_from_environ() -> AiSettings | None:
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        return None
    qdrant_url = os.environ.get("QDRANT_URL", "http://127.0.0.1:6333").strip()
    collection = (
        os.environ.get("QDRANT_COLLECTION", "job_finder").strip() or "job_finder"
    )
    return AiSettings(
        openai_api_key=api_key,
        qdrant_url=qdrant_url or "http://127.0.0.1:6333",
        collection=collection,
    )
