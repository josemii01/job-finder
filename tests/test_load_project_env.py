import os

from job_finder.bootstrap.project_dotenv import load_project_env


def test_load_project_env_fills_missing_vars(monkeypatch, tmp_path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("LOCAL_LLM_MODEL=from-dotenv\n", encoding="utf-8")
    monkeypatch.delenv("LOCAL_LLM_MODEL", raising=False)
    monkeypatch.setattr(
        "job_finder.bootstrap.project_dotenv.PROJECT_ROOT",
        tmp_path,
    )
    load_project_env()
    assert os.environ.get("LOCAL_LLM_MODEL") == "from-dotenv"


def test_load_project_env_does_not_override(monkeypatch, tmp_path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("LOCAL_LLM_MODEL=from-dotenv\n", encoding="utf-8")
    monkeypatch.setenv("LOCAL_LLM_MODEL", "from-shell")
    monkeypatch.setattr(
        "job_finder.bootstrap.project_dotenv.PROJECT_ROOT",
        tmp_path,
    )
    load_project_env()
    assert os.environ.get("LOCAL_LLM_MODEL") == "from-shell"
