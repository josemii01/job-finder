from __future__ import annotations

import re
import subprocess
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError
from job_finder.infrastructure.browser.open_chrome import (
    CHROME_PORT_FILE,
    DEFAULT_PROFILE_DIRNAME,
    open_chrome,
)
from job_finder.shared.project_paths import PROJECT_ROOT

CDP_WAIT_SECONDS = 30.0
CDP_POLL_SECONDS = 0.25


def ensure_chrome_open(project_root: Path | None = None) -> int:
    """Start dedicated Chrome with CDP when no listener is ready; return the port."""
    root = project_root or PROJECT_ROOT
    port = _ready_port(root)
    if port is not None:
        return port

    port_path = root / "data" / CHROME_PORT_FILE
    if port_path.is_file():
        port_path.unlink()

    recovered = discover_chrome_debug_port(root / "data" / DEFAULT_PROFILE_DIRNAME)
    if recovered is not None:
        port_path.parent.mkdir(parents=True, exist_ok=True)
        port_path.write_text(str(recovered), encoding="utf-8")
        return recovered

    try:
        port = open_chrome(project_root=root)
    except (FileNotFoundError, OSError) as exc:
        raise DailyShortlistError(
            "could not start dedicated Chrome for listing"
        ) from exc

    _wait_for_cdp(root, port)
    return port


def _ready_port(root: Path) -> int | None:
    port_path = root / "data" / CHROME_PORT_FILE
    if not port_path.is_file():
        return None
    text = port_path.read_text(encoding="utf-8").strip()
    if not text.isdigit():
        return None
    port = int(text)
    if _cdp_responds(port):
        return port
    return None


def _cdp_responds(port: int) -> bool:
    url = f"http://127.0.0.1:{port}/json/version"
    try:
        with urlopen(url, timeout=1.0) as response:
            return response.status == 200
    except (URLError, OSError, ValueError):
        return False


def _wait_for_cdp(root: Path, port: int) -> None:
    deadline = time.monotonic() + CDP_WAIT_SECONDS
    while time.monotonic() < deadline:
        if _cdp_responds(port):
            return
        time.sleep(CDP_POLL_SECONDS)
    port_path = root / "data" / CHROME_PORT_FILE
    if port_path.is_file():
        port_path.unlink(missing_ok=True)
    raise DailyShortlistError("could not start dedicated Chrome for listing")


def discover_chrome_debug_port(profile_dir: Path) -> int | None:
    """Find dedicated Chrome CDP port if still running (Windows WMI)."""
    if not profile_dir.is_dir():
        return None
    profile_key = str(profile_dir.resolve()).casefold()
    try:
        proc = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-CimInstance Win32_Process -Filter \"Name='chrome.exe'\" | "
                "Select-Object -ExpandProperty CommandLine",
            ],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if proc.returncode != 0:
        return None
    for line in proc.stdout.splitlines():
        if profile_key not in line.casefold():
            continue
        match = re.search(r"--remote-debugging-port=(\d+)", line)
        if not match:
            continue
        port = int(match.group(1))
        if _cdp_responds(port):
            return port
    return None
