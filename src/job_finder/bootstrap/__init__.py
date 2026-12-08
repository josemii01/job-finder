"""Raíz de composición: API pública para el notebook y scripts."""

from job_finder.bootstrap.ensure_chrome import ensure_chrome_open
from job_finder.bootstrap.first_login import DailyShortlistLoginError, first_login
from job_finder.bootstrap.list_daily_shortlist import (
    DailyShortlistError,
    DailyShortlistView,
    ShortlistItemView,
    check_local_files,
    list_daily_shortlist,
)
from job_finder.bootstrap.mark_offer import mark_offer
from job_finder.bootstrap.purge_old_offers import PurgeOldOffersError, purge_old_offers

__all__ = [
    "DailyShortlistError",
    "DailyShortlistLoginError",
    "DailyShortlistView",
    "PurgeOldOffersError",
    "ShortlistItemView",
    "check_local_files",
    "ensure_chrome_open",
    "first_login",
    "list_daily_shortlist",
    "mark_offer",
    "purge_old_offers",
]
