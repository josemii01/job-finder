from __future__ import annotations

from job_finder.application.local_llm_settings import LocalLlmSettings
from job_finder.shared.errors import validation_error

_EMPTY_RESPONSE = validation_error(
    code="local_llm.empty_response",
    message="local LLM returned an empty response",
    field="content",
)


class OpenAiCompatibleLocalChat:
    def __init__(self, settings: LocalLlmSettings) -> None:
        from openai import OpenAI

        self._client = OpenAI(
            base_url=settings.base_url,
            api_key="local",
            timeout=settings.timeout_s,
        )
        self._model = settings.model

    def complete(self, *, system: str, user: str, max_tokens: int | None = None) -> str:
        try:
            kwargs: dict[str, object] = {
                "model": self._model,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                "temperature": 0.2,
                # Qwen3.x + llama.cpp: sin esto content vacío (solo reasoning_content).
                "extra_body": {
                    "chat_template_kwargs": {"enable_thinking": False},
                },
            }
            if max_tokens is not None:
                kwargs["max_tokens"] = max_tokens
            response = self._client.chat.completions.create(**kwargs)
        except Exception as exc:
            raise validation_error(
                code="local_llm.request_failed",
                message=(
                    "local LLM request failed: check that llama.cpp is running "
                    "and LOCAL_LLM_BASE_URL is correct"
                ),
                field="local_llm",
            ) from exc
        if not response.choices:
            raise _EMPTY_RESPONSE
        message = response.choices[0].message
        content = message.content
        if content is None or not content.strip():
            reasoning = getattr(message, "reasoning_content", None)
            if isinstance(reasoning, str) and reasoning.strip():
                raise validation_error(
                    code="local_llm.empty_response",
                    message=(
                        "local LLM returned only internal reasoning, no document text "
                        "(Qwen3 thinking mode); update llama-server or retry"
                    ),
                    field="content",
                )
            raise _EMPTY_RESPONSE
        return content.strip()
