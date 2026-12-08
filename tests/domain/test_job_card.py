from pathlib import Path

from job_finder.domain.job_card import extract_job_cards

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def test_fixture_list_yields_known_cards() -> None:
    html = (FIXTURES / "ai_job_list.html").read_text(encoding="utf-8")
    cards = extract_job_cards(html)
    assert len(cards) == 2
    first, second = cards
    assert first.id == "9001"
    assert first.title == "Python Developer"
    assert first.company == "Acme Corp"
    assert first.location == "Madrid, Spain"
    assert second.id == "9002"
    assert second.title == "Backend Engineer"
    assert second.company == "Beta SL"
    assert second.location == "Remote"


def test_rf05_non_empty_fixture_must_extract_cards() -> None:
    """Fails if DOM anchors break and a populated list yields zero cards."""
    html = (FIXTURES / "ai_job_list.html").read_text(encoding="utf-8")
    cards = extract_job_cards(html)
    assert len(cards) > 0


def test_cb03_empty_fixture_returns_no_cards() -> None:
    html = (FIXTURES / "ai_job_list_empty.html").read_text(encoding="utf-8")
    assert extract_job_cards(html) == ()
