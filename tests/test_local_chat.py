from job_finder.application.local_llm_settings import LocalLlmSettings
from job_finder.infrastructure.ai.local_chat import OpenAiCompatibleLocalChat


class _FakeCompletions:
    def __init__(self, content: str | None) -> None:
        self._content = content
        self.calls: list[dict[str, object]] = []

    def create(self, **kwargs: object) -> object:
        self.calls.append(kwargs)

        class _Message:
            def __init__(self, text: str | None) -> None:
                self.content = text

        class _Choice:
            def __init__(self, text: str | None) -> None:
                self.message = _Message(text)

        class _Response:
            def __init__(self, text: str | None) -> None:
                self.choices = [] if text is None else [_Choice(text)]

        return _Response(self._content)


class _FakeOpenAI:
    def __init__(self, content: str | None) -> None:
        self.chat = type("Chat", (), {"completions": _FakeCompletions(content)})()


def test_open_ai_compatible_local_chat_returns_content(monkeypatch) -> None:
    fake = _FakeOpenAI("# Carta\n\nHola")
    monkeypatch.setattr("openai.OpenAI", lambda **_: fake)
    client = OpenAiCompatibleLocalChat(
        LocalLlmSettings(base_url="http://127.0.0.1:8080/v1", model="test")
    )
    text = client.complete(system="sys", user="usr", max_tokens=2048)
    assert text.startswith("# Carta")
    call = fake.chat.completions.calls[0]
    assert call["max_tokens"] == 2048
    assert call["extra_body"] == {
        "chat_template_kwargs": {"enable_thinking": False},
    }


def test_open_ai_compatible_local_chat_rejects_empty(monkeypatch) -> None:
    monkeypatch.setattr("openai.OpenAI", lambda **_: _FakeOpenAI("   "))
    client = OpenAiCompatibleLocalChat(
        LocalLlmSettings(base_url="http://127.0.0.1:8080/v1", model="test")
    )
    try:
        client.complete(system="sys", user="usr")
    except Exception as exc:
        assert "empty" in str(exc).lower()
    else:
        raise AssertionError("expected empty response error")
