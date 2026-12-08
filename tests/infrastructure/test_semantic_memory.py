from datetime import UTC, datetime
from unittest.mock import MagicMock, patch

import pytest

from job_finder.application.ai_settings import AiSettings
from job_finder.infrastructure.ai.semantic_memory import (
    Mem0SemanticMemory,
    _offer_embed_text,
)


@pytest.fixture
def settings() -> AiSettings:
    return AiSettings(
        openai_api_key="sk-test-secret",
        qdrant_url="http://127.0.0.1:6333",
        collection="job_finder",
    )


def test_offer_embed_text_excludes_company_and_contact_fields() -> None:
    text = _offer_embed_text("Backend Dev", "Python APIs")
    assert "Acme" not in text
    assert "Backend Dev" in text
    assert "Python APIs" in text


@patch("mem0.Memory")
def test_save_evaluated_offer_embeds_title_and_description_only(
    memory_cls: MagicMock, settings: AiSettings
) -> None:
    client = memory_cls.return_value
    client.get_all.return_value = {"results": []}

    memory = Mem0SemanticMemory(settings)
    instant = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)
    memory.save_evaluated_offer(
        offer_id="job-1",
        title="Data Engineer",
        description="Spark and dbt",
        saved_at=instant,
        company="SecretCo",
        total=88,
    )

    client.add.assert_called_once()
    args, kwargs = client.add.call_args
    assert args[0] == "Data Engineer\n\nSpark and dbt"
    assert "SecretCo" not in args[0]
    assert kwargs["infer"] is False
    assert kwargs["metadata"]["offer_id"] == "job-1"
    assert kwargs["metadata"]["company"] == "SecretCo"
    assert kwargs["metadata"]["total"] == 88


@patch("mem0.Memory")
def test_api_error_does_not_leak_api_key(
    memory_cls: MagicMock, settings: AiSettings
) -> None:
    client = memory_cls.return_value
    client.get_all.side_effect = RuntimeError("auth failed sk-test-secret")

    memory = Mem0SemanticMemory(settings)
    with pytest.raises(Exception) as exc_info:
        memory.list_offer_records()

    assert "sk-test-secret" not in str(exc_info.value)
    assert exc_info.value.__cause__ is None
