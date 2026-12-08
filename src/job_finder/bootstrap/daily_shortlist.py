from collections.abc import Callable
from pathlib import Path

from job_finder.application.build_daily_shortlist import build_daily_shortlist
from job_finder.domain.models import Shortlist
from job_finder.shared.project_paths import PROJECT_ROOT


def create_daily_shortlist_runner(
    project_root: Path | None = None,
) -> Callable[[], Shortlist]:
    from job_finder.infrastructure.storage.criteria import YamlCriteriaSource
    from job_finder.infrastructure.storage.fake_offer_source import InMemoryOfferSource
    from job_finder.infrastructure.storage.offer_state import SqliteOfferStateStore
    from job_finder.infrastructure.storage.profile import FileProfileSource
    from job_finder.infrastructure.storage.run_block import FileRunBlocker
    from job_finder.infrastructure.storage.run_log import JsonlRunLogWriter

    root = project_root or PROJECT_ROOT
    data = root / "data"
    return build_daily_shortlist(
        profile_source=FileProfileSource(root / "profile.md"),
        criteria_source=YamlCriteriaSource(root / "criteria.yaml"),
        offer_source=InMemoryOfferSource(),
        state_store=SqliteOfferStateStore(data / "offer-state.sqlite"),
        run_blocker=FileRunBlocker(data / "run-block"),
        run_log_writer=JsonlRunLogWriter(data / "runs.jsonl"),
    )
