from enum import Enum

from job_finder.domain.models import DomainModel


class RiskKind(str, Enum):
    CAPTCHA = "captcha"
    UNUSUAL_ACTIVITY = "unusual_activity"
    SESSION_CLOSED = "session_closed"


class RiskSignal(DomainModel):
    kind: RiskKind
    detail: str = ""


_URL_MARKERS: tuple[tuple[str, RiskKind], ...] = (
    ("captcha", RiskKind.CAPTCHA),
    ("checkpoint", RiskKind.SESSION_CLOSED),
    ("challenge", RiskKind.SESSION_CLOSED),
    ("/login", RiskKind.SESSION_CLOSED),
    ("unusual", RiskKind.UNUSUAL_ACTIVITY),
)

_TITLE_MARKERS: tuple[tuple[str, RiskKind], ...] = (
    ("captcha", RiskKind.CAPTCHA),
    ("security verification", RiskKind.CAPTCHA),
    ("sign in", RiskKind.SESSION_CLOSED),
    ("unusual activity", RiskKind.UNUSUAL_ACTIVITY),
)


def detect_risk(
    *,
    url: str,
    title: str,
    iframe_srcs: tuple[str, ...] = (),
) -> RiskSignal | None:
    url_lower = url.casefold()
    for needle, kind in _URL_MARKERS:
        if needle in url_lower:
            return RiskSignal(kind=kind, detail=kind.value)
    title_lower = title.casefold()
    for needle, kind in _TITLE_MARKERS:
        if needle in title_lower:
            return RiskSignal(kind=kind, detail=kind.value)
    for src in iframe_srcs:
        src_lower = src.casefold()
        if "captcha" in src_lower or "challenge" in src_lower:
            return RiskSignal(kind=RiskKind.CAPTCHA, detail=RiskKind.CAPTCHA.value)
    return None
