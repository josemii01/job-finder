"""Abre Chrome/Edge en el JupyterLab que ya está en marcha."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

RUNTIME = Path.home() / "AppData" / "Roaming" / "jupyter" / "runtime"


def _browser() -> Path:
    for candidate in (
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    ):
        if candidate.is_file():
            return candidate
    raise SystemExit("Chrome o Edge no encontrados")


def _server_info() -> dict:
    files = sorted(RUNTIME.glob("jpserver-*.json"), key=lambda p: p.stat().st_mtime)
    if not files:
        raise SystemExit("No hay Jupyter en marcha. Arranca: uv run jupyter lab")
    return json.loads(files[-1].read_text(encoding="utf-8"))


def _notebook_url(info: dict) -> str:
    token = str(info.get("token") or "")
    root = Path(str(info.get("root_dir") or ""))
    if root.name == "notebooks":
        path = "/lab/tree/daily_shortlist.ipynb"
    else:
        path = "/lab/tree/notebooks/daily_shortlist.ipynb"
    url = f"http://127.0.0.1:{info.get('port', 8888)}{path}"
    if token:
        url = f"{url}?token={token}"
    return url


def main() -> int:
    url = _notebook_url(_server_info())
    print(url)
    subprocess.Popen([str(_browser()), "--new-window", url])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
