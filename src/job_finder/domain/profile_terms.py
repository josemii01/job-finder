from __future__ import annotations

import re

from job_finder.domain.models import DomainModel


class ProfileTerms(DomainModel):
    dominated: tuple[str, ...] = ()
    learning: tuple[str, ...] = ()


_SECTION_SPLIT = re.compile(r"^##\s+", re.MULTILINE)
_SUBSECTION_SPLIT = re.compile(r"^###\s+", re.MULTILINE)
_TERM_SPLIT = re.compile(r",|\s+y\s+|\s+and\s+", re.IGNORECASE)


def extract_profile_terms(markdown: str) -> ProfileTerms:
    stack_body = _section_body(markdown, "Stack")
    if stack_body is None:
        return ProfileTerms()
    dominated_raw = _subsection_body(stack_body, "Dominado")
    learning_raw = _subsection_body(stack_body, "En aprendizaje")
    return ProfileTerms(
        dominated=_parse_terms(dominated_raw),
        learning=_parse_terms(learning_raw),
    )


def _section_body(markdown: str, title: str) -> str | None:
    parts = _SECTION_SPLIT.split(markdown)
    for chunk in parts[1:]:
        lines = chunk.splitlines()
        if not lines:
            continue
        heading = lines[0].strip()
        if heading.casefold() == title.casefold():
            return "\n".join(lines[1:])
    return None


def _subsection_body(section: str, title: str) -> str | None:
    parts = _SUBSECTION_SPLIT.split(section)
    for chunk in parts[1:]:
        lines = chunk.splitlines()
        if not lines:
            continue
        heading = lines[0].strip()
        if heading.casefold() == title.casefold():
            body_lines: list[str] = []
            for line in lines[1:]:
                if line.startswith("### "):
                    break
                body_lines.append(line)
            return "\n".join(body_lines).strip()
    return None


def _parse_terms(raw: str | None) -> tuple[str, ...]:
    if not raw:
        return ()
    text = raw.strip()
    if text.endswith("."):
        text = text[:-1].strip()
    terms: list[str] = []
    for piece in _TERM_SPLIT.split(text):
        term = piece.strip()
        if term:
            terms.append(term)
    return tuple(terms)
