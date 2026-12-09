from typing import Literal, Protocol

TemplateKind = Literal["cover_letter", "cv"]


class TemplateSource(Protocol):
    def load(self, kind: TemplateKind) -> str: ...
