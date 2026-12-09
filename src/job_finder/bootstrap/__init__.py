"""Raíz de composición: API pública para el notebook y scripts."""

from job_finder.bootstrap.ensure_chrome import ensure_chrome_open
from job_finder.bootstrap.export_daily_shortlist import export_daily_shortlist
from job_finder.bootstrap.first_login import DailyShortlistLoginError, first_login
from job_finder.bootstrap.generate_cover_letter import generate_cover_letter
from job_finder.bootstrap.generate_personalized_cv import generate_personalized_cv
from job_finder.bootstrap.list_daily_shortlist import (
    DailyShortlistError,
    DailyShortlistView,
    ShortlistItemView,
    check_local_files,
    list_daily_shortlist,
)
from job_finder.bootstrap.mark_offer import mark_offer
from job_finder.bootstrap.open_offer import open_offer
from job_finder.bootstrap.project_dotenv import load_project_env
from job_finder.bootstrap.purge_old_offers import PurgeOldOffersError, purge_old_offers

load_project_env()

__all__ = [
    "DailyShortlistError",
    "DailyShortlistLoginError",
    "DailyShortlistView",
    "PurgeOldOffersError",
    "ShortlistItemView",
    "check_local_files",
    "ensure_chrome_open",
    "export_daily_shortlist",
    "first_login",
    "generate_cover_letter",
    "generate_personalized_cv",
    "list_daily_shortlist",
    "mark_offer",
    "open_offer",
    "purge_old_offers",
]
