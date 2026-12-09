from job_finder.application import __name__ as application_name
from job_finder.bootstrap import __name__ as bootstrap_name
from job_finder.domain import __name__ as domain_name
from job_finder.infrastructure.ai import __name__ as ai_name
from job_finder.infrastructure.browser import __name__ as browser_name
from job_finder.infrastructure.storage import __name__ as storage_name
from job_finder.shared.project_paths import PROJECT_ROOT


def test_bootstrap_facade_exports() -> None:
    from job_finder import bootstrap

    assert hasattr(bootstrap, "list_daily_shortlist")
    assert hasattr(bootstrap, "first_login")
    assert hasattr(bootstrap, "check_local_files")
    assert hasattr(bootstrap, "ensure_chrome_open")
    assert hasattr(bootstrap, "DailyShortlistError")
    assert hasattr(bootstrap, "DailyShortlistView")
    assert hasattr(bootstrap, "purge_old_offers")
    assert hasattr(bootstrap, "mark_offer")
    assert hasattr(bootstrap, "open_offer")
    assert hasattr(bootstrap, "export_daily_shortlist")
    assert hasattr(bootstrap, "generate_cover_letter")
    assert hasattr(bootstrap, "generate_personalized_cv")


def test_package_imports() -> None:
    assert domain_name.endswith("domain")
    assert application_name.endswith("application")
    assert bootstrap_name.endswith("bootstrap")
    assert browser_name.endswith("browser")
    assert storage_name.endswith("storage")
    assert ai_name.endswith("ai")
    assert PROJECT_ROOT.name == "job-finder"
