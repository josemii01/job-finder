from typing import Protocol


class LocalLlmClient(Protocol):
    def complete(
        self, *, system: str, user: str, max_tokens: int | None = None
    ) -> str: ...
