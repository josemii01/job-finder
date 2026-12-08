from pathlib import Path

from job_finder.shared.errors import validation_error


class FileRunBlocker:
    def __init__(self, path: Path) -> None:
        self._path = path

    def is_blocked(self) -> bool:
        return self._path.exists()


class FileRunBrake:
    """Writes run-block and raises; implements RunBrake."""

    def __init__(self, path: Path) -> None:
        self._path = path

    def engage(self, *, reason: str) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text("", encoding="utf-8")
        raise validation_error(
            code="run.risk",
            message=reason,
            field="run-block",
        )
