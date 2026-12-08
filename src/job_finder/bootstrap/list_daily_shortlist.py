from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from job_finder.domain.models import Shortlist
from job_finder.shared.errors import DomainError
from job_finder.shared.project_paths import PROJECT_ROOT

TECHNICAL_ERROR_MESSAGE = "A technical error occurred. Check logs locally."


class DailyShortlistError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


@dataclass(frozen=True)
class ShortlistItemView:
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
            except Exception:
                raise DailyShortlistError(TECHNICAL_ERROR_MESSAGE) from None
        else:
            raise DailyShortlistError(TECHNICAL_ERROR_MESSAGE) from None
    return _to_view(shortlist)


def _run_with_optional_thread(root: Path) -> Shortlist:
    try:
        return _run_shortlist(root)
    except Exception as exc:
        if _should_retry_in_thread(exc):
            return _run_in_thread(root)
        raise


def _run_in_thread(root: Path) -> Shortlist:
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(_run_shortlist, root)
        return future.result()


def _run_shortlist(root: Path) -> Shortlist:
    from job_finder.bootstrap.ai_settings import load_ai_settings_from_environ
    from job_finder.bootstrap.linkedin_shortlist import create_linkedin_shortlist_runner
    from job_finder.bootstrap.semantic_memory import try_create_semantic_memory

    memory = None
    settings = load_ai_settings_from_environ()
    if settings is not None:
        memory = try_create_semantic_memory(settings)

    execute = create_linkedin_shortlist_runner(root, semantic_memory=memory)
    return execute()


def _should_retry_in_thread(exc: BaseException) -> bool:
    text = str(exc).casefold()
    needles = ("asyncio", "cannot run", "sync api inside")
    return any(needle in text for needle in needles)


def _domain_to_daily(exc: DomainError) -> DailyShortlistError:
    if exc.code == "run.risk":
        return DailyShortlistError(
            "collection stopped due to risk signal; Chrome was left open. "
            "Review the page, then remove data/run-block when safe."
        )
    if exc.code == "session.login_required":
        return DailyShortlistError(
            "first LinkedIn login required: run the first-login step, "
            "then open Chrome with open_chrome before listing."
        )
    if exc.code == "session.automation_detected":
        return DailyShortlistError(exc.message)
    if exc.code == "run.blocked":
        return DailyShortlistError(exc.message)
    if exc.code == "collect.zero_cards":
        return DailyShortlistError(exc.message)
    return DailyShortlistError(exc.message)


def _to_view(shortlist: Shortlist) -> DailyShortlistView:
    items: list[ShortlistItemView] = []
    for scored in shortlist.items:
        score = scored.score
        items.append(
            ShortlistItemView(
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
    message = "" if items else "sin ofertas hoy"
    return DailyShortlistView(items=tuple(items), message=message)
