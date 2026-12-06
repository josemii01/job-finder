from job_finder.shared.project_paths import PROJECT_ROOT


def test_gitignore_keeps_local_secrets_out() -> None:
    text = (PROJECT_ROOT / ".gitignore").read_text(encoding="utf-8")
    for path in ("profile.md", "criteria.yaml", ".env", "data/"):
        assert path in text


def test_example_templates_are_fictional() -> None:
    profile = (PROJECT_ROOT / "profile.example.md").read_text(encoding="utf-8")
    criteria = (PROJECT_ROOT / "criteria.example.yaml").read_text(encoding="utf-8")
    assert "Ada Ejemplo" in profile
    assert "desired_seniority" in criteria
    assert "accepted_languages" in criteria
