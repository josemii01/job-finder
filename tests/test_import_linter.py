from __future__ import annotations

import subprocess

from job_finder.shared.project_paths import PROJECT_ROOT


def _lint_imports() -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["lint-imports"],
        cwd=PROJECT_ROOT,
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def test_lint_imports_passes() -> None:
    completed = _lint_imports()
    assert completed.returncode == 0, completed.stdout + completed.stderr


def test_domain_playwright_import_fails_contract() -> None:
    probe = (
        PROJECT_ROOT / "src" / "job_finder" / "domain" / "_illegal_playwright_probe.py"
    )
    try:
        probe.write_text("import playwright\n", encoding="utf-8")
        completed = _lint_imports()
        assert completed.returncode != 0
        combined = completed.stdout + completed.stderr
        assert "Playwright solo en browser" in combined
    finally:
        probe.unlink(missing_ok=True)
