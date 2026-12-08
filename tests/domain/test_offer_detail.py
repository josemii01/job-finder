from pathlib import Path

from job_finder.domain.offer_detail import extract_offer_detail

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def test_fixture_detail_extracts_description_and_signals() -> None:
    html = (FIXTURES / "ai_job_detail.html").read_text(encoding="utf-8")
    detail = extract_offer_detail(html)
    assert detail.offer_id == "9001"
    assert "Build APIs with Python" in detail.description
    assert "Acme Corp builds developer tools" in detail.company_about
    assert detail.signals == ("Full-time", "Remote-friendly")
