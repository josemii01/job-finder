from typing import Any, Protocol


class RunLogWriter(Protocol):
    def append(self, record: dict[str, Any]) -> None: ...
