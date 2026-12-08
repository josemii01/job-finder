from pathlib import Path

import pytest

from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError
from job_finder.bootstrap.open_offer import open_offer
from job_finder.infrastructure.browser.chrome_session import ChromeSession


def test_invalid_url_does_not_navigate(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    called = {"ensure": False, "goto": False}

    def fake_ensure(_root: Path) -> None:
        called["ensure"] = True

    monkeypatch.setattr(
        "job_finder.bootstrap.ensure_chrome.ensure_chrome_open",
        fake_ensure,
    )

    class FakeSession:
        def goto(self, _url: str) -> None:
            called["goto"] = True

        def close(self) -> None:
            return None

    def fake_connect(cls, *, project_root=None):
        return FakeSession()

    monkeypatch.setattr(ChromeSession, "connect", classmethod(fake_connect))

    with pytest.raises(DailyShortlistError):
        open_offer("https://evil.com/jobs/view/1", project_root=tmp_path)
    assert called["ensure"] is False
    assert called["goto"] is False


def test_valid_url_navigates(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    navigated: list[str] = []

    monkeypatch.setattr(
        "job_finder.bootstrap.ensure_chrome.ensure_chrome_open",
        lambda _root: None,
    )

    class FakeSession:
        def goto(self, url: str) -> None:
            navigated.append(url)

        def close(self) -> None:
            return None

    def fake_connect(cls, *, project_root=None):
        return FakeSession()

    monkeypatch.setattr(ChromeSession, "connect", classmethod(fake_connect))

    url = "https://www.linkedin.com/jobs/view/12345/"
    open_offer(url, project_root=tmp_path)
    assert navigated == [url]
