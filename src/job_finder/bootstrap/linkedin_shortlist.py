from collections.abc import Callable
from pathlib import Path

from job_finder.application.build_daily_shortlist import build_daily_shortlist
from job_finder.application.semantic_memory import SemanticMemory
from job_finder.domain.models import Shortlist
from job_finder.shared.project_paths import PROJECT_ROOT


def create_linkedin_shortlist_runner(
    project_root: Path | None = None,
    semantic_memory: SemanticMemory | None = None,
) -> Callable[[], Shortlist]:
    """Shortlist usando Chrome conectado y recolección LinkedIn (fase 06)."""
    from job_finder.infrastructure.browser.chrome_session import ChromeSession
    from job_finder.infrastructure.browser.linkedin_jobs import LinkedInJobSearch
    from job_finder.infrastructure.storage.criteria import YamlCriteriaSource
    from job_finder.infrastructure.storage.offer_state import SqliteOfferStateStore
    from job_finder.infrastructure.storage.profile import FileProfileSource
    from job_finder.infrastructure.storage.run_block import FileRunBlocker, FileRunBrake
    from job_finder.infrastructure.storage.run_log import JsonlRunLogWriter

    root = project_root or PROJECT_ROOT
    data = root / "data"
    criteria_source = YamlCriteriaSource(root / "criteria.yaml")
    session = ChromeSession.connect(project_root=root)
    criteria = criteria_source.load()
    state_store = SqliteOfferStateStore(data / "offer-state.sqlite")
    offer_source = LinkedInJobSearch(
        session.page,
        criteria,
        state_store,
        FileRunBrake(data / "run-block"),
    )
    return build_daily_shortlist(
        profile_source=FileProfileSource(root / "profile.md"),
        criteria_source=criteria_source,
        offer_source=offer_source,
        state_store=state_store,
        run_blocker=FileRunBlocker(data / "run-block"),
        run_log_writer=JsonlRunLogWriter(data / "runs.jsonl"),
        semantic_memory=semantic_memory,
    )
