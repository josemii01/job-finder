import importlib
from pathlib import Path

import pytest

from job_finder.bootstrap.ensure_chrome import ensure_chrome_open
from job_finder.bootstrap.list_daily_shortlist import DailyShortlistError

ensure_mod = importlib.import_module("job_finder.bootstrap.ensure_chrome")


def test_ensure_reuses_listening_port(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    data = tmp_path / "data"
    data.mkdir()
    (data / "chrome-port").write_text("9333", encoding="utf-8")
    opened: list[int] = []

    monkeypatch.setattr(ensure_mod, "_cdp_responds", lambda port: port == 9333)
    monkeypatch.setattr(
        ensure_mod,
        "open_chrome",
        lambda **_kwargs: opened.append(1) or 9444,
    )
    assert ensure_chrome_open(tmp_path) == 9333
    assert opened == []


def test_ensure_starts_chrome_when_port_missing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    tmp_path.mkdir(exist_ok=True)

    def fake_open(**kwargs: object) -> int:
        assert kwargs.get("project_root") == tmp_path
        data = tmp_path / "data"
        data.mkdir(exist_ok=True)
        (data / "chrome-port").write_text("9555", encoding="utf-8")
        return 9555

    monkeypatch.setattr(ensure_mod, "open_chrome", fake_open)
    monkeypatch.setattr(ensure_mod, "_cdp_responds", lambda port: port == 9555)
    assert ensure_chrome_open(tmp_path) == 9555


def test_ensure_recovers_port_when_file_missing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    profile = tmp_path / "data" / "chrome-profile"
    profile.mkdir(parents=True)

    monkeypatch.setattr(ensure_mod, "_ready_port", lambda _r: None)
    monkeypatch.setattr(ensure_mod, "discover_chrome_debug_port", lambda _p: 9777)
    assert ensure_chrome_open(tmp_path) == 9777
    assert (tmp_path / "data" / "chrome-port").read_text(encoding="utf-8") == "9777"


def test_ensure_maps_chrome_start_failure(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(ensure_mod, "_ready_port", lambda _r: None)
    monkeypatch.setattr(ensure_mod, "discover_chrome_debug_port", lambda _p: None)

    def fail(**_kwargs: object) -> int:
        raise FileNotFoundError("no chrome")

    monkeypatch.setattr(ensure_mod, "open_chrome", fail)
    monkeypatch.setattr(ensure_mod, "_wait_for_cdp", lambda *_a: None)
    with pytest.raises(DailyShortlistError) as exc_info:
        ensure_chrome_open(tmp_path)
    assert "could not start dedicated Chrome" in exc_info.value.message
