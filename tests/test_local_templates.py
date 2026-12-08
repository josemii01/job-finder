from job_finder.shared.project_paths import PROJECT_ROOT


def test_gitignore_keeps_local_secrets_out() -> None:
    text = (PROJECT_ROOT / ".gitignore").read_text(encoding="utf-8")
    for path in ("profile.md", "criteria.yaml", ".env", "data/"):
        assert path in text


def test_example_templates_are_fictional() -> None:
    profile = (PROJECT_ROOT / "profile.example.md").read_text(encoding="utf-8")
    criteria = (PROJECT_ROOT / "criteria.example.yaml").read_text(encoding="utf-8")
    assert "Ada Martín" in profile
    assert "Dominado" in profile
    assert "desired_seniority" in criteria
    assert "accepted_languages" in criteria
    ventura = (PROJECT_ROOT / "criteria.ventura.example.yaml").read_text(
        encoding="utf-8"
    )
    assert "searches:" in ventura
    assert "fit_threshold:" in ventura
