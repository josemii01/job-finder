from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from job_finder.infrastructure.browser.open_chrome import open_chrome


def test_cb01_start_failure_does_not_leave_port_file(tmp_path: Path) -> None:
    data = tmp_path / "data"
    data.mkdir()
    port_path = data / "chrome-port"

    with patch(
        "job_finder.infrastructure.browser.open_chrome._resolve_chrome_executable",
        return_value="chrome",
    ):
        with patch(
            "job_finder.infrastructure.browser.open_chrome.subprocess.Popen",
            side_effect=OSError("spawn failed"),
        ):
            with pytest.raises(OSError):
                open_chrome(project_root=tmp_path, profile_dir=data / "chrome-profile")

    assert not port_path.exists()


def test_open_chrome_writes_localhost_port(tmp_path: Path) -> None:
    data = tmp_path / "data"
    data.mkdir()
    port_path = data / "chrome-port"

    with patch(
        "job_finder.infrastructure.browser.open_chrome._resolve_chrome_executable",
        return_value="chrome",
    ):
        with patch(
            "job_finder.infrastructure.browser.open_chrome._pick_free_port",
            return_value=9222,
        ):
            popen = MagicMock()
            with patch(
                "job_finder.infrastructure.browser.open_chrome.subprocess.Popen",
                popen,
            ):
                port = open_chrome(
                    project_root=tmp_path, profile_dir=data / "chrome-profile"
                )

    assert port == 9222
    assert port_path.read_text(encoding="utf-8") == "9222"
    args = popen.call_args[0][0]
    assert any(
        "127.0.0.1" in arg or "remote-debugging-address=127.0.0.1" in arg
        for arg in args
    )
    assert any("9222" in arg for arg in args)
    assert args[-1] == "about:blank"
    assert "--new-window" in args


def test_open_chrome_can_start_on_linkedin_login(tmp_path: Path) -> None:
    data = tmp_path / "data"
    data.mkdir()
    with patch(
        "job_finder.infrastructure.browser.open_chrome._resolve_chrome_executable",
        return_value="chrome",
    ):
        popen = MagicMock()
        with patch(
            "job_finder.infrastructure.browser.open_chrome.subprocess.Popen",
            popen,
        ):
            open_chrome(
                project_root=tmp_path,
                profile_dir=data / "chrome-profile",
                start_url="https://www.linkedin.com/login",
            )
    assert popen.call_args[0][0][-1] == "https://www.linkedin.com/login"
