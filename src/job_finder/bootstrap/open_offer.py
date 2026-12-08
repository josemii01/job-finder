from __future__ import annotations

from pathlib import Path
from urllib.parse import urlparse

from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError
from job_finder.shared.errors import DomainError
from job_finder.shared.project_paths import PROJECT_ROOT

_ALLOWED_HOSTS = frozenset({"www.linkedin.com", "linkedin.com"})


def open_offer(url: str, *, project_root: Path | None = None) -> None:
    normalized = _validate_linkedin_job_view_url(url)
    root = project_root or PROJECT_ROOT
    from job_finder.bootstrap.ensure_chrome import ensure_chrome_open
    from job_finder.infrastructure.browser.chrome_session import ChromeSession

    try:
        ensure_chrome_open(root)
        session = ChromeSession.connect(project_root=root)
        try:
            session.goto(normalized)
        finally:
            session.close()
    except DailyShortlistError:
        raise
    except DomainError as exc:
        raise _domain_to_daily(exc) from exc
    except Exception:
        raise DailyShortlistError(
            "could not open the job page in dedicated Chrome"
        ) from None


def _validate_linkedin_job_view_url(url: str) -> str:
    text = url.strip()
    if not text:
        raise DailyShortlistError("job URL cannot be empty")
    parsed = urlparse(text)
    if parsed.scheme != "https":
        raise DailyShortlistError("job URL must use https")
    host = (parsed.hostname or "").casefold()
    if host not in _ALLOWED_HOSTS:
        raise DailyShortlistError("job URL must be a linkedin.com jobs view link")
    path = parsed.path or ""
    if not path.startswith("/jobs/view/"):
        raise DailyShortlistError("job URL path must start with /jobs/view/")
    return text


def _domain_to_daily(exc: DomainError) -> DailyShortlistError:
    if exc.code == "chrome.port.missing":
        return DailyShortlistError(
            "Chrome not ready: run the listing step or open dedicated Chrome first"
        )
    if exc.code in ("chrome.connect.failed", "chrome.port.invalid"):
        return DailyShortlistError(
            "could not connect to dedicated Chrome; keep the window open and retry"
        )
    if exc.code == "session.login_required":
        return DailyShortlistError(
            "first LinkedIn login required: run the first-login step (step 2)"
        )
    if exc.code == "session.automation_detected":
        return DailyShortlistError(exc.message)
    return DailyShortlistError(exc.message)
