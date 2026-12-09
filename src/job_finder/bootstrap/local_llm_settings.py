from __future__ import annotations

import os

from job_finder.application.local_llm_settings import LocalLlmSettings


def load_local_llm_settings() -> LocalLlmSettings | None:
    base_url = os.environ.get("LOCAL_LLM_BASE_URL", "").strip()
    model = os.environ.get("LOCAL_LLM_MODEL", "").strip()
    if not base_url or not model:
        return None
    timeout_raw = os.environ.get("LOCAL_LLM_TIMEOUT_S", "120").strip() or "120"
    try:
        timeout_s = float(timeout_raw)
    except ValueError:
        timeout_s = 120.0
    return LocalLlmSettings(
        base_url=base_url.rstrip("/"),
        model=model,
        timeout_s=timeout_s,
    )
