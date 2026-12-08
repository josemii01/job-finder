from __future__ import annotations

from pathlib import Path

from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError
from job_finder.infrastructure.browser.open_chrome import open_chrome
from job_finder.shared.errors import DomainError
from job_finder.shared.project_paths import PROJECT_ROOT


def first_login(project_root: Path | None = None) -> str:
    """Open dedicated Chrome and block until the user closes it after manual login."""
    root = project_root or PROJECT_ROOT
    if _session_already_valid(root):
        return "session already valid: cookie li_at present in dedicated Chrome"
    try:
        open_chrome(project_root=root, block_until_exit=True)
    except (FileNotFoundError, OSError) as exc:
        raise DailyShortlistLoginError(str(exc)) from exc
    return (
        "Chrome closed after manual login. "
        "Next: run open_chrome in a terminal and keep that window open for listing."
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
    except DomainError:
        return False
