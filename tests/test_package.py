from job_finder.application import __name__ as application_name
from job_finder.bootstrap import __name__ as bootstrap_name
from job_finder.domain import __name__ as domain_name
from job_finder.infrastructure.ai import __name__ as ai_name
from job_finder.infrastructure.browser import __name__ as browser_name
from job_finder.infrastructure.storage import __name__ as storage_name
from job_finder.shared.project_paths import PROJECT_ROOT


def test_package_imports() -> None:
    assert domain_name.endswith("domain")
    assert application_name.endswith("application")
    assert bootstrap_name.endswith("bootstrap")
    assert browser_name.endswith("browser")
    assert storage_name.endswith("storage")
    assert ai_name.endswith("ai")
    assert PROJECT_ROOT.name == "job-finder"
