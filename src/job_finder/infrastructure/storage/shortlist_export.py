from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ShortlistMarkdownItem:
    title: str
    company: str
    total: int
    url: str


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
        for item in items:
            lines.append(f"- **{item.title}** — {item.company} — {item.total}")
            lines.append(f"  {item.url}")
            lines.append("")
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")