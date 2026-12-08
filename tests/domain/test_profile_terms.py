from job_finder.domain.profile_terms import extract_profile_terms
from job_finder.domain.text_match import in_list
from job_finder.shared.project_paths import PROJECT_ROOT


def test_example_profile_extracts_dominated_and_learning() -> None:
    markdown = (PROJECT_ROOT / "profile.example.md").read_text(encoding="utf-8")
    terms = extract_profile_terms(markdown)
    assert in_list("Python", terms.dominated)
    assert in_list("PostgreSQL", terms.dominated)
    assert terms.learning == ("Go",)


def test_missing_stack_sections_return_empty() -> None:
    terms = extract_profile_terms("# Solo resumen\n\nSin stack.")
    assert terms.dominated == ()
    assert terms.learning == ()


def test_stack_without_subsections_is_empty() -> None:
    markdown = "## Stack\n\nSolo texto suelto.\n\n## Idiomas\n\nES."
    terms = extract_profile_terms(markdown)
    assert terms.dominated == ()
    assert terms.learning == ()


def test_splits_commas_and_conjunctions() -> None:
    markdown = """## Stack

### Dominado

Rust, Elixir y Kotlin.

### En aprendizaje

TypeScript and Zig.
"""
    terms = extract_profile_terms(markdown)
    assert terms.dominated == ("Rust", "Elixir", "Kotlin")
    assert terms.learning == ("TypeScript", "Zig")
