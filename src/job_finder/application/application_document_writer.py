from pathlib import Path
from typing import Literal, Protocol

ApplicationDocumentKind = Literal["cover_letter", "cv"]


class ApplicationDocumentWriter(Protocol):
    def write(
        self,
        offer_id: str,
        kind: ApplicationDocumentKind,
        content: str,
    ) -> Path: ...
