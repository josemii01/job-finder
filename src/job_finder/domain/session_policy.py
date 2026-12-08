from enum import Enum


class SessionVerdict(str, Enum):
    ACCEPTED = "accepted"
    LOGIN_REQUIRED = "login_required"
    AUTOMATION_DETECTED = "automation_detected"


def evaluate_session(*, has_li_at: bool, automation_detected: bool) -> SessionVerdict:
    if automation_detected:
        return SessionVerdict.AUTOMATION_DETECTED
    if not has_li_at:
        return SessionVerdict.LOGIN_REQUIRED
    return SessionVerdict.ACCEPTED
