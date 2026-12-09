from pathlib import Path

from job_finder.application.template_source import TemplateKind
from job_finder.shared.errors import not_found_error, validation_error

_TEMPLATE_NAMES: dict[TemplateKind, str] = {
    "cover_letter": "cover-letter.md",
    "cv": "cv.md",
}


class FileTemplateSource:
    def __init__(self, project_root: Path) -> None:
        self._root = project_root

    def load(self, kind: TemplateKind) -> str:
        name = _TEMPLATE_NAMES[kind]
        path = self._root / name
        if not path.is_file():
            raise not_found_error(
                code="template.missing",
                message=f"missing local file: {name}",
                path=str(path),
            )
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise validation_error(
                code="template.unreadable",
                message=f"template file unreadable: {name}",
                field="path",
            ) from exc
        if not text.strip():
            raise validation_error(
                code="template.empty",
                message=f"template file empty: {name}",
                field="path",
            )
        return text
