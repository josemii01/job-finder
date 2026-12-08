import importlib
import shutil
from pathlib import Path

import pytest

from job_finder.bootstrap.list_daily_shortlist import (
    TECHNICAL_ERROR_MESSAGE,
    DailyShortlistError,
    list_daily_shortlist,
)
from job_finder.domain.models import FitScore, Offer, ScoredOffer, Shortlist
from job_finder.shared.errors import validation_error
from job_finder.shared.project_paths import PROJECT_ROOT

list_mod = importlib.import_module("job_finder.bootstrap.list_daily_shortlist")


def _write_local_files(tmp_path: Path) -> None:
    shutil.copy(PROJECT_ROOT / "profile.example.md", tmp_path / "profile.md")
    shutil.copy(PROJECT_ROOT / "criteria.example.yaml", tmp_path / "criteria.yaml")
    (tmp_path / "data").mkdir(exist_ok=True)


def test_missing_profile_names_file(tmp_path: Path) -> None:
    shutil.copy(PROJECT_ROOT / "criteria.example.yaml", tmp_path / "criteria.yaml")
    with pytest.raises(DailyShortlistError) as exc_info:
        list_daily_shortlist(tmp_path)
    assert "profile.md" in exc_info.value.message


def test_run_block_stops_with_message(tmp_path: Path) -> None:
    _write_local_files(tmp_path)
    (tmp_path / "data" / "run-block").write_text("", encoding="utf-8")
    with pytest.raises(DailyShortlistError) as exc_info:
        list_daily_shortlist(tmp_path)
    assert "run-block" in exc_info.value.message


def test_returns_view_with_scores(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _write_local_files(tmp_path)

    def fake_runner(root: Path):
        def execute() -> Shortlist:
            offer = Offer(id="1", title="Dev", company="Acme", location="Remote")
            score = FitScore(
                stack=80,
                seniority=70,
                modality_location=90,
                salary=60,
                company_confidence=50,
                size=40,
                total=72,
            )
            return Shortlist(items=(ScoredOffer(offer=offer, score=score),))

        return execute

    monkeypatch.setattr(list_mod, "_run_shortlist", lambda root: fake_runner(root)())
    view = list_daily_shortlist(tmp_path)
    assert view.items[0].id == "1"
    assert view.items[0].url == "https://www.linkedin.com/jobs/view/1"
    assert view.items[0].total == 72
    assert view.items[0].notes["stack"] == 80
    assert "1 en shortlist" in view.summary


def test_domain_risk_maps_to_safe_message(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _write_local_files(tmp_path)

    def boom(_root: Path) -> Shortlist:
        raise validation_error(code="run.risk", message="hidden", field="run-block")

    monkeypatch.setattr(list_mod, "_run_shortlist", boom)
    with pytest.raises(DailyShortlistError) as exc_info:
        list_daily_shortlist(tmp_path)
    assert "Chrome was left open" in exc_info.value.message
    assert "hidden" not in exc_info.value.message


def test_technical_error_is_generic(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _write_local_files(tmp_path)

    def boom(_root: Path) -> Shortlist:
        raise RuntimeError("secret-path C:\\cookies\\li_at")

    monkeypatch.setattr(list_mod, "_run_shortlist", boom)
    with pytest.raises(DailyShortlistError) as exc_info:
        list_daily_shortlist(tmp_path)
    assert exc_info.value.message == TECHNICAL_ERROR_MESSAGE
    assert "li_at" not in exc_info.value.message


def test_retries_in_thread_on_asyncio_message(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _write_local_files(tmp_path)
    calls = {"n": 0}

    def flaky(_root: Path) -> Shortlist:
        calls["n"] += 1
        if calls["n"] == 1:
            raise RuntimeError("cannot run sync api inside asyncio loop")
        offer = Offer(id="1", title="Dev", company="Acme")
        score = FitScore(
            stack=100,
            seniority=100,
            modality_location=100,
            salary=100,
            company_confidence=100,
            size=100,
            total=100,
        )
        return Shortlist(items=(ScoredOffer(offer=offer, score=score),))

    monkeypatch.setattr(list_mod, "_run_shortlist", flaky)
    view = list_daily_shortlist(tmp_path)
    assert view.items[0].total == 100
    assert calls["n"] == 2
