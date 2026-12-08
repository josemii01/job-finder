from __future__ import annotations

import os
import shutil
import socket
import subprocess
import sys
from pathlib import Path

from job_finder.shared.project_paths import PROJECT_ROOT

CHROME_PORT_FILE = "chrome-port"
DEFAULT_PROFILE_DIRNAME = "chrome-profile"


def _resolve_chrome_executable() -> str:
    env_path = os.environ.get("CHROME_EXECUTABLE")
    if env_path and Path(env_path).is_file():
        return env_path
    which = (
        shutil.which("chrome")
        or shutil.which("google-chrome")
        or shutil.which("chromium")
    )
    if which:
        return which
    windows = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    if windows.is_file():
        return str(windows)
    windows_x86 = Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe")
    if windows_x86.is_file():
        return str(windows_x86)
    raise FileNotFoundError("Chrome executable not found; set CHROME_EXECUTABLE")


def _clear_stale_profile_locks(user_data: Path) -> None:
    """Drop leftover Chrome singleton files so a new window can start."""
    for name in ("SingletonLock", "SingletonCookie", "SingletonSocket"):
        lock = user_data / name
        if not lock.exists() and not lock.is_symlink():
            continue
        try:
            lock.unlink(missing_ok=True)
        except OSError:
            pass


def _pick_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def open_chrome(
    *,
    project_root: Path | None = None,
    profile_dir: Path | None = None,
    block_until_exit: bool = False,
    start_url: str = "about:blank",
) -> int:
    root = project_root or PROJECT_ROOT
    data = root / "data"
    data.mkdir(parents=True, exist_ok=True)
    port_path = data / CHROME_PORT_FILE
    if port_path.exists():
        port_path.unlink()

    user_data = profile_dir or (data / DEFAULT_PROFILE_DIRNAME)
    user_data.mkdir(parents=True, exist_ok=True)
    _clear_stale_profile_locks(user_data)
    port = _pick_free_port()
    chrome = _resolve_chrome_executable()
    args = [
        chrome,
        f"--user-data-dir={user_data}",
        "--remote-debugging-address=127.0.0.1",
        f"--remote-debugging-port={port}",
        "--new-window",
        "--no-first-run",
        "--no-default-browser-check",
        "--hide-crash-restore-bubble",
        start_url,
    ]
    try:
        process = subprocess.Popen(
            args,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
        )
    except OSError as exc:
        if port_path.exists():
            port_path.unlink()
        raise OSError(f"failed to start Chrome: {exc}") from exc

    port_path.write_text(str(port), encoding="utf-8")
    if block_until_exit:
        process.wait()
        if port_path.exists():
            port_path.unlink()
    return port


def main() -> None:
    try:
        port = open_chrome()
    except (FileNotFoundError, OSError) as exc:
        print(exc, file=sys.stderr)
        raise SystemExit(1) from exc
    print(f"Chrome started with CDP on 127.0.0.1:{port}")
    print(
        "Port written to data/chrome-port. "
        "Log in manually; the tool will not close Chrome."
    )


if __name__ == "__main__":
    main()
