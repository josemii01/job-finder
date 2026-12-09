import json
import re

from job_finder.shared.project_paths import PROJECT_ROOT

NOTEBOOK = PROJECT_ROOT / "notebooks" / "daily_shortlist.ipynb"
FORBIDDEN = (
    "job_finder.domain",
    "job_finder.infrastructure",
    "playwright",
    "job_finder.bootstrap.list_daily_shortlist",
    "job_finder.bootstrap.first_login",
)
AUTO_MARK_PATTERN = re.compile(
    r"items\[0\].*mark_offer\([^)]*[\"']pendiente[\"']",
    re.DOTALL,
)


def test_notebook_has_seven_code_cells_without_outputs() -> None:
    data = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    code_cells = [c for c in data["cells"] if c["cell_type"] == "code"]
    assert len(code_cells) == 7
    all_source = ""
    for cell in code_cells:
        assert cell.get("outputs") == []
        source = "".join(cell.get("source", []))
        all_source += source
        for token in FORBIDDEN:
            assert token not in source
    assert "from job_finder import bootstrap" in all_source
    assert "bootstrap.check_local_files" in all_source
    assert "bootstrap.first_login" in all_source
    assert "bootstrap.list_daily_shortlist" in all_source
    assert "bootstrap.mark_offer" in all_source
    assert "decisions = {" in all_source
    assert "Id:" in all_source or "item.id" in all_source
    assert not AUTO_MARK_PATTERN.search(all_source)
    assert "bootstrap.export_daily_shortlist" in all_source
    assert "bootstrap.open_offer" in all_source
    assert "bootstrap.generate_cover_letter" in all_source
    assert "bootstrap.generate_personalized_cv" in all_source
    assert "bootstrap.DailyShortlistError" in all_source
