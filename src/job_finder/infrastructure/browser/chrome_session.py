from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from playwright.sync_api import Browser, Page, Playwright, sync_playwright

from job_finder.domain.session_policy import SessionVerdict, evaluate_session
from job_finder.infrastructure.browser.open_chrome import CHROME_PORT_FILE
from job_finder.shared.errors import not_found_error, validation_error
from job_finder.shared.project_paths import PROJECT_ROOT

LI_AT_COOKIE = "li_at"
_NAV_TIMEOUT_MS = 60_000


@dataclass
class ChromeSession:
    _playwright: Playwright
    _browser: Browser
    _page: Page
    _port_path: Path

    @classmethod
    def connect(cls, *, project_root: Path | None = None) -> ChromeSession:
        root = project_root or PROJECT_ROOT
        port_path = root / "data" / CHROME_PORT_FILE
        if not port_path.is_file():
            raise not_found_error(
                code="chrome.port.missing",
                message="chrome not ready: run open_chrome and keep the window open",
                path=str(port_path),
            )
        port_text = port_path.read_text(encoding="utf-8").strip()
        if not port_text.isdigit():
            raise validation_error(
                code="chrome.port.invalid",
                message="invalid chrome-port file",
                field="chrome-port",
            )
        playwright = sync_playwright().start()
        try:
            browser = playwright.chromium.connect_over_cdp(
                f"http://127.0.0.1:{port_text}"
            )
        except Exception as exc:
            playwright.stop()
            raise validation_error(
                code="chrome.connect.failed",
                message="could not connect to Chrome on localhost; is it still open?",
                field="chrome-port",
            ) from exc
        if not browser.contexts:
            browser.close()
            playwright.stop()
            raise validation_error(
                code="chrome.connect.failed",
                message="Chrome has no browser context",
                field="chrome-port",
            )
        context = browser.contexts[0]
        page = context.pages[0] if context.pages else context.new_page()
        session = cls(
            _playwright=playwright,
            _browser=browser,
            _page=page,
            _port_path=port_path,
        )
        automation_detected = bool(page.evaluate("() => Boolean(navigator.webdriver)"))
        has_li_at = session._has_login_cookie(context)
        verdict = evaluate_session(
            has_li_at=has_li_at,
            automation_detected=automation_detected,
        )
        if verdict is SessionVerdict.AUTOMATION_DETECTED:
            session._disconnect_only()
            raise validation_error(
                code="session.automation_detected",
                message=(
                    "session rejected: browser automation detected "
                    "(use the dedicated Chrome window from open_chrome)"
                ),
                field="webdriver",
            )
        if verdict is SessionVerdict.LOGIN_REQUIRED:
            session._disconnect_only()
            raise validation_error(
                code="session.login_required",
                message=(
                    "first LinkedIn login required: sign in manually "
                    "in the dedicated Chrome window"
                ),
                field="li_at",
            )
        return session

    def _has_login_cookie(self, context: Any) -> bool:
        cookies = context.cookies()
        return any(
            cookie.get("name") == LI_AT_COOKIE and cookie.get("value")
            for cookie in cookies
        )

    def _disconnect_only(self) -> None:
        try:
            self._browser.close()
        finally:
            self._playwright.stop()

    @property
    def page(self) -> Page:
        return self._page

    def goto(self, url: str) -> None:
        self._page.goto(
            url,
            timeout=_NAV_TIMEOUT_MS,
            wait_until="domcontentloaded",
        )

    def close(self) -> None:
        """Disconnect Playwright only; Chrome and chrome-port stay for the next run."""
        try:
            self._browser.close()
        finally:
            self._playwright.stop()
