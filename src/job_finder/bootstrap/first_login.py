from __future__ import annotations

from pathlib import Path

from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError
from job_finder.infrastructure.browser.open_chrome import open_chrome
from job_finder.shared.project_paths import PROJECT_ROOT

LINKEDIN_LOGIN_URL = "https://www.linkedin.com/login"


def first_login(project_root: Path | None = None) -> str:
    """Open dedicated Chrome and block until the user closes it after manual login."""
    root = project_root or PROJECT_ROOT
    if _session_already_valid(root):
        return (
            "session already valid: cookie li_at present in dedicated Chrome. "
            "No new window: run the listing step next."
        )
    try:
        open_chrome(
            project_root=root,
            block_until_exit=True,
            start_url=LINKEDIN_LOGIN_URL,
        )
    except DailyShortlistLoginError:
        raise
    except Exception:
        raise DailyShortlistLoginError(
            "could not open dedicated Chrome for LinkedIn login"
        ) from None
    return (
        "Chrome closed after manual login. "
        "Next: run the listing step; dedicated Chrome opens automatically if needed."
    )


class DailyShortlistLoginError(DailyShortlistError):
    """Login-step errors; still a DailyShortlistError for the notebook facade."""


def _session_already_valid(root: Path) -> bool:
    port_path = root / "data" / "chrome-port"
    if not port_path.is_file():
        return False
    try:
        from job_finder.infrastructure.browser.chrome_session import ChromeSession

        session = ChromeSession.connect(project_root=root)
        session.close()
        return True
    except Exception:
        # Jupyter has a running asyncio loop; Playwright sync connect fails there.
        # Treat as no session so login Chrome can still open.
        return False
