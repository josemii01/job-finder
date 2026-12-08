from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from job_finder.infrastructure.browser.chrome_session import ChromeSession
from job_finder.shared.errors import DomainError


def _mock_browser(*, cookies: list[dict], webdriver: bool = False) -> MagicMock:
    page = MagicMock()
    page.evaluate.return_value = webdriver
    context = MagicMock()
    context.pages = [page]
    context.cookies.return_value = cookies
    browser = MagicMock()
    browser.contexts = [context]
    return browser


def test_connect_uses_localhost_port_and_page(tmp_path: Path) -> None:
    data = tmp_path / "data"
    data.mkdir()
    (data / "chrome-port").write_text("9333", encoding="utf-8")

    browser = _mock_browser(cookies=[{"name": "li_at", "value": "token"}])
    playwright = MagicMock()

    with patch(
        "job_finder.infrastructure.browser.chrome_session.sync_playwright"
    ) as sync_pw:
        sync_pw.return_value.start.return_value = playwright
        playwright.chromium.connect_over_cdp.return_value = browser
        session = ChromeSession.connect(project_root=tmp_path)

    playwright.chromium.connect_over_cdp.assert_called_once_with(
        "http://127.0.0.1:9333"
    )
    assert session.page is browser.contexts[0].pages[0]
    session.close()
    assert (data / "chrome-port").read_text(encoding="utf-8") == "9333"


def test_automation_detected_rejects_session(tmp_path: Path) -> None:
    data = tmp_path / "data"
    data.mkdir()
    (data / "chrome-port").write_text("9333", encoding="utf-8")

    browser = _mock_browser(
        cookies=[{"name": "li_at", "value": "token"}], webdriver=True
    )
    playwright = MagicMock()

    with patch(
        "job_finder.infrastructure.browser.chrome_session.sync_playwright"
    ) as sync_pw:
        sync_pw.return_value.start.return_value = playwright
        playwright.chromium.connect_over_cdp.return_value = browser

        with pytest.raises(DomainError) as exc_info:
            ChromeSession.connect(project_root=tmp_path)

    assert exc_info.value.code == "session.automation_detected"
    assert (data / "chrome-port").exists()


def test_cb02_missing_li_at_raises_login_required(tmp_path: Path) -> None:
    data = tmp_path / "data"
    data.mkdir()
    (data / "chrome-port").write_text("9333", encoding="utf-8")

    browser = _mock_browser(cookies=[])
    playwright = MagicMock()

    with patch(
        "job_finder.infrastructure.browser.chrome_session.sync_playwright"
    ) as sync_pw:
        sync_pw.return_value.start.return_value = playwright
        playwright.chromium.connect_over_cdp.return_value = browser

        with pytest.raises(DomainError) as exc_info:
            ChromeSession.connect(project_root=tmp_path)

    assert exc_info.value.code == "session.login_required"
    assert (data / "chrome-port").exists()


def test_missing_port_file_raises(tmp_path: Path) -> None:
    with pytest.raises(DomainError) as exc_info:
        ChromeSession.connect(project_root=tmp_path)
    assert exc_info.value.code == "chrome.port.missing"
