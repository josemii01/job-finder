from __future__ import annotations

import json
import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from job_finder.bootstrap.shortlist_snapshots import save_shortlist_snapshots
from job_finder.domain.models import Shortlist
from job_finder.shared.errors import DomainError
from job_finder.shared.project_paths import PROJECT_ROOT

TECHNICAL_ERROR_MESSAGE = "A technical error occurred. Check logs locally."
LINKEDIN_JOB_VIEW_URL = "https://www.linkedin.com/jobs/view/{offer_id}"


class DailyShortlistError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


@dataclass(frozen=True)
class ShortlistItemView:
    id: str
    url: str
    title: str
    company: str
    location: str
    total: int
    notes: dict[str, int]
    signals: tuple[str, ...] = ()


@dataclass(frozen=True)
class DailyShortlistView:
    items: tuple[ShortlistItemView, ...]
    message: str
    summary: str


def check_local_files(project_root: Path | None = None) -> None:
    root = project_root or PROJECT_ROOT
    for name in ("profile.md", "criteria.yaml"):
        path = root / name
        if not path.is_file():
            raise DailyShortlistError(f"missing local file: {name}")


def list_daily_shortlist(
    project_root: Path | None = None,
) -> DailyShortlistView:
    root = project_root or PROJECT_ROOT
    check_local_files(root)
    run_block = root / "data" / "run-block"
    if run_block.exists():
        raise DailyShortlistError(
            "run blocked: remove data/run-block manually before listing"
        )
    try:
        shortlist = _run_with_optional_thread(root)
    except DailyShortlistError:
        raise
    except DomainError as exc:
        raise _domain_to_daily(exc) from exc
    except Exception as exc:
        if _should_retry_in_thread(exc):
            try:
                shortlist = _run_in_thread(root)
            except DailyShortlistError:
                raise
            except DomainError as inner:
                raise _domain_to_daily(inner) from inner
            except Exception as inner:
                raise _to_daily_or_technical(inner) from None
        else:
            raise _to_daily_or_technical(exc) from None
    save_shortlist_snapshots(shortlist, root)
    return _to_view(shortlist, root)


def _run_with_optional_thread(root: Path) -> Shortlist:
    try:
        return _run_shortlist(root)
    except DailyShortlistError:
        raise
    except DomainError:
        raise
    except Exception as exc:
        if _should_retry_in_thread(exc):
            return _run_in_thread(root)
        raise


def _to_daily_or_technical(exc: BaseException) -> DailyShortlistError:
    if _is_playwright_timeout(exc):
        return DailyShortlistError(
            "LinkedIn did not respond in time: keep Chrome open and retry, "
            "or check your connection."
        )
    return DailyShortlistError(TECHNICAL_ERROR_MESSAGE)


def _run_in_thread(root: Path) -> Shortlist:
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(_run_shortlist, root)
        return future.result()


def _run_shortlist(root: Path) -> Shortlist:
    from job_finder.bootstrap.ai_settings import load_ai_settings_from_environ
    from job_finder.bootstrap.ensure_chrome import ensure_chrome_open
    from job_finder.bootstrap.linkedin_shortlist import create_linkedin_shortlist_runner
    from job_finder.bootstrap.semantic_memory import try_create_semantic_memory

    ensure_chrome_open(root)

    memory = None
    settings = load_ai_settings_from_environ()
    if settings is not None:
        memory = try_create_semantic_memory(settings)

    execute = create_linkedin_shortlist_runner(root, semantic_memory=memory)
    return execute()


def _should_retry_in_thread(exc: BaseException) -> bool:
    text = f"{type(exc).__name__} {exc}".casefold()
    needles = ("asyncio", "cannot run", "sync api inside")
    return any(needle in text for needle in needles)


def _is_playwright_timeout(exc: BaseException) -> bool:
    name = type(exc).__name__
    return name == "TimeoutError" and "playwright" in type(exc).__module__.casefold()


def _domain_to_daily(exc: DomainError) -> DailyShortlistError:
    if exc.code == "run.risk":
        return DailyShortlistError(
            "collection stopped due to risk signal; Chrome was left open. "
            "Review the page, then remove data/run-block when safe."
        )
    if exc.code == "session.login_required":
        return DailyShortlistError(
            "first LinkedIn login required: run the first-login step "
            "(step 2), sign in in the Chrome window, then list again."
        )
    if exc.code == "session.automation_detected":
        return DailyShortlistError(exc.message)
    if exc.code == "run.blocked":
        return DailyShortlistError(exc.message)
    if exc.code == "collect.zero_cards":
        return DailyShortlistError(exc.message)
    return DailyShortlistError(exc.message)


def _to_view(shortlist: Shortlist, project_root: Path) -> DailyShortlistView:
    items: list[ShortlistItemView] = []
    for scored in shortlist.items:
        score = scored.score
        offer_id = scored.offer.id
        items.append(
            ShortlistItemView(
                id=offer_id,
                url=LINKEDIN_JOB_VIEW_URL.format(offer_id=offer_id),
                title=scored.offer.title,
                company=scored.offer.company,
                location=scored.offer.location,
                total=score.total,
                notes={
                    "stack": score.stack,
                    "seniority": score.seniority,
                    "modality_location": score.modality_location,
                    "salary": score.salary,
                    "company_confidence": score.company_confidence,
                    "size": score.size,
                },
                signals=(),
            )
        )
    message = "" if items else _empty_shortlist_message(project_root)
    summary = _format_run_summary(
        _last_run_log_line(project_root),
        shortlist_count=len(items),
    )
    return DailyShortlistView(items=tuple(items), message=message, summary=summary)


def _format_run_summary(
    run_line: dict[str, object] | None,
    *,
    shortlist_count: int,
) -> str:
    if run_line is None:
        return (
            f"Pasada: 0 abiertas, 0 ya vistas, 0 excluidas, 0 bajo umbral, "
            f"{shortlist_count} en shortlist."
        )
    collected = int(run_line.get("offers_collected", 0))
    skipped = int(run_line.get("skipped_already_seen", 0))
    excluded = int(run_line.get("excluded", 0))
    below = int(run_line.get("below_threshold", 0))
    in_shortlist = int(run_line.get("shortlist_count", shortlist_count))
    return (
        f"Pasada: {collected} abiertas, {skipped} ya vistas, {excluded} excluidas, "
        f"{below} bajo umbral, {in_shortlist} en shortlist."
    )


def _empty_shortlist_message(project_root: Path) -> str:
    run_line = _last_run_log_line(project_root)
    threshold = _fit_threshold(project_root)
    if run_line is None:
        return "sin ofertas hoy"
    collected = int(run_line.get("offers_collected", 0))
    if collected == 0:
        return (
            "sin ofertas hoy (0 ofertas nuevas abiertas; las ya vistas no se "
            "repite. Borra data/offer-state.sqlite solo si quieres forzar "
            "revisión desde cero.)"
        )
    if threshold is not None:
        return (
            f"sin ofertas hoy ({collected} ofertas revisadas en esta pasada, "
            f"ninguna con puntuación ≥ {threshold})"
        )
    return f"sin ofertas hoy ({collected} ofertas revisadas en esta pasada)"


def _last_run_log_line(project_root: Path) -> dict[str, object] | None:
    path = project_root / "data" / "runs.jsonl"
    if not path.is_file():
        return None
    last = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped:
            last = stripped
    if not last:
        return None
    try:
        payload = json.loads(last)
    except json.JSONDecodeError:
        return None
    return payload if isinstance(payload, dict) else None


def _fit_threshold(project_root: Path) -> int | None:
    criteria_path = project_root / "criteria.yaml"
    if not criteria_path.is_file():
        return None
    match = re.search(
        r"fit_threshold:\s*(\d+)",
        criteria_path.read_text(encoding="utf-8"),
    )
    if not match:
        return None
    return int(match.group(1))
