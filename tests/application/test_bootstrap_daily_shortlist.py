import shutil
from pathlib import Path

from job_finder.bootstrap.daily_shortlist import create_daily_shortlist_runner
from job_finder.shared.project_paths import PROJECT_ROOT


def test_bootstrap_runner_lists_fake_offers_without_chrome(tmp_path: Path) -> None:
    shutil.copy(PROJECT_ROOT / "profile.example.md", tmp_path / "profile.md")
    shutil.copy(PROJECT_ROOT / "criteria.example.yaml", tmp_path / "criteria.yaml")
    data = tmp_path / "data"
    data.mkdir()

    execute = create_daily_shortlist_runner(tmp_path)
    shortlist = execute()

    assert len(shortlist.items) <= 5
    assert all(item.score.total > 0 for item in shortlist.items)
