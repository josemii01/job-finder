import importlib
from pathlib import Path

import pytest

from job_finder.bootstrap.first_login import DailyShortlistLoginError, first_login

first_login_mod = importlib.import_module("job_finder.bootstrap.first_login")


def test_first_login_waits_for_chrome_exit(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    calls: list[bool] = []

    def fake_open_chrome(**kwargs) -> int:
        calls.append(kwargs.get("block_until_exit", False))
        assert "linkedin.com/login" in str(kwargs.get("start_url", ""))
        return 9333

    monkeypatch.setattr(first_login_mod, "_session_already_valid", lambda _r: False)
    monkeypatch.setattr(first_login_mod, "open_chrome", fake_open_chrome)
    message = first_login(tmp_path)
    assert calls == [True]
    assert "listing step" in message


def test_first_login_skips_when_session_valid(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(first_login_mod, "_session_already_valid", lambda _r: True)
    opened: list[int] = []

    def fake_open_chrome(**_kwargs) -> int:
        opened.append(1)
        return 0

    monkeypatch.setattr(first_login_mod, "open_chrome", fake_open_chrome)
    message = first_login(tmp_path)
    assert opened == []
    assert "already valid" in message


def test_session_check_treats_playwright_asyncio_as_no_session(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    data = tmp_path / "data"
    data.mkdir()
    (data / "chrome-port").write_text("9222", encoding="utf-8")

    class Boom:
        @classmethod
        def connect(cls, **_kwargs: object) -> object:
            raise RuntimeError("cannot run sync api inside asyncio loop")

    monkeypatch.setattr(
        "job_finder.infrastructure.browser.chrome_session.ChromeSession",
        Boom,
    )
    assert first_login_mod._session_already_valid(tmp_path) is False


def test_first_login_maps_chrome_failure(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def fail(**_kwargs) -> int:
        raise FileNotFoundError("no chrome")

    monkeypatch.setattr(first_login_mod, "_session_already_valid", lambda _r: False)
    monkeypatch.setattr(first_login_mod, "open_chrome", fail)
    with pytest.raises(DailyShortlistLoginError):
        first_login(tmp_path)
