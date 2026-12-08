from job_finder.domain.risk_signal import RiskKind, detect_risk


def test_detect_captcha_in_url() -> None:
    signal = detect_risk(url="https://www.linkedin.com/checkpoint/captcha", title="")
    assert signal is not None
    assert signal.kind is RiskKind.CAPTCHA


def test_detect_session_closed_from_title() -> None:
    signal = detect_risk(url="https://www.linkedin.com/feed/", title="Sign in")
    assert signal is not None
    assert signal.kind is RiskKind.SESSION_CLOSED


def test_no_risk_on_normal_jobs_page() -> None:
    signal = detect_risk(
        url="https://www.linkedin.com/jobs/search-results/?keywords=python",
        title="Jobs search",
        iframe_srcs=(),
    )
    assert signal is None


def test_no_risk_on_feed_with_invisible_recaptcha_iframe() -> None:
    signal = detect_risk(
        url="https://www.linkedin.com/feed/",
        title="Feed | LinkedIn",
        iframe_srcs=(
            "https://www.google.com/recaptcha/enterprise/anchor?size=invisible",
        ),
    )
    assert signal is None


def test_risk_on_linkedin_checkpoint_iframe() -> None:
    signal = detect_risk(
        url="https://www.linkedin.com/feed/",
        title="Feed | LinkedIn",
        iframe_srcs=("https://www.linkedin.com/checkpoint/challenge/iframe.html",),
    )
    assert signal is not None
    assert signal.kind is RiskKind.CAPTCHA
