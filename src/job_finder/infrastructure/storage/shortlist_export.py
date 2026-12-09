from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ShortlistMarkdownItem:
    title: str
    company: str
    total: int
    url: str
    offer_id: str
    decision: str
    location: str = ""
    notes: dict[str, int] | None = None
    signals: tuple[str, ...] = ()


def _format_notes(notes: dict[str, int] | None) -> str:
    if not notes:
        return "ninguna"
    return ", ".join(f"{key}: {value}" for key, value in sorted(notes.items()))


def _format_signals(signals: tuple[str, ...]) -> str:
    if not signals:
        return "ninguna"
    return ", ".join(signals)


def write_shortlist_markdown(
    path: Path,
    *,
    date_iso: str,
    items: tuple[ShortlistMarkdownItem, ...],
    summary: str = "",
) -> None:
    lines = [f"# Shortlist {date_iso}", ""]
    if not items:
        lines.append("Sin ofertas en shortlist.")
        if summary.strip():
            lines.extend(["", summary.strip()])
    else:
        if summary.strip():
            lines.append(summary.strip())
            lines.append("")
        for index, item in enumerate(items, start=1):
            lines.append(f"### {index}. {item.title}")
            lines.append(f"- Empresa: {item.company}")
            if item.location.strip():
                lines.append(f"- Ubicación: {item.location.strip()}")
            lines.append(f"- Total: {item.total}")
            lines.append(f"- Id: {item.offer_id}")
            lines.append(f"- Decisión: {item.decision}")
            lines.append(f"- Subnotas: {_format_notes(item.notes)}")
            lines.append(f"- Señales: {_format_signals(item.signals)}")
            lines.append(f"- URL: {item.url}")
            lines.append("")
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
