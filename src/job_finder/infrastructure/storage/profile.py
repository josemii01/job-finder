from pathlib import Path

from job_finder.shared.errors import not_found_error, validation_error


class FileProfileSource:
    def __init__(self, path: Path) -> None:
        self._path = path

    def load(self) -> str:
        if not self._path.exists():
            raise not_found_error(
                code="profile.missing",
                message=f"profile file missing: {self._path}",
                path=str(self._path),
            )
        try:
            text = self._path.read_text(encoding="utf-8")
        except OSError as exc:
            raise validation_error(
                code="profile.unreadable",
                message=f"profile file unreadable: {self._path}",
                field="path",
            ) from exc
        if not text.strip():
            raise validation_error(
                code="profile.empty",
                message=f"profile file empty: {self._path}",
                field="path",
            )
        return text
