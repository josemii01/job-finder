from pathlib import Path

from job_finder.application.application_document_writer import ApplicationDocumentKind

_FILENAMES: dict[ApplicationDocumentKind, str] = {
    "cover_letter": "cover-letter.md",
    "cv": "cv.md",
}


class FileApplicationDocumentWriter:
    def __init__(self, applications_root: Path) -> None:
        self._root = applications_root

    def write(
        self,
        offer_id: str,
        kind: ApplicationDocumentKind,
        content: str,
    ) -> Path:
        if not content.strip():
            raise ValueError("application document content cannot be empty")
        directory = self._root / offer_id
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / _FILENAMES[kind]
        path.write_text(content.rstrip() + "\n", encoding="utf-8")
        return path
