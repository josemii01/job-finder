import pytest

from job_finder.domain.session_policy import SessionVerdict, evaluate_session


@pytest.mark.parametrize(
    ("has_li_at", "automation_detected", "expected"),
    [
        (True, False, SessionVerdict.ACCEPTED),
        (False, False, SessionVerdict.LOGIN_REQUIRED),
        (True, True, SessionVerdict.AUTOMATION_DETECTED),
        (False, True, SessionVerdict.AUTOMATION_DETECTED),
    ],
)
def test_evaluate_session(
    has_li_at: bool, automation_detected: bool, expected: SessionVerdict
) -> None:
    assert (
        evaluate_session(has_li_at=has_li_at, automation_detected=automation_detected)
        is expected
    )
