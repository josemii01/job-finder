import json
from pathlib import Path
from typing import Any

_FORBIDDEN_KEYS = frozenset(
    {
        "cookie",
        "cookies",
        "li_at",
        "password",
        "secret",
        "token",
        "api_key",
        "openai_api_key",
    }
)


class JsonlRunLogWriter:
    def __init__(self, path: Path) -> None:
        self._path = path

    def append(self, record: dict[str, Any]) -> None:
        cleaned = {
            key: value
            for key, value in record.items()
            if key.casefold() not in _FORBIDDEN_KEYS
        }
        self._path.parent.mkdir(parents=True, exist_ok=True)
        line = json.dumps(cleaned, ensure_ascii=False, sort_keys=True)
        with self._path.open("a", encoding="utf-8") as handle:
            handle.write(line + "\n")
