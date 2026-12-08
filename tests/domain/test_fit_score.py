from job_finder.domain.fit_score import score_offer
from job_finder.domain.models import FitScore
from tests.domain.factories import make_criteria, make_offer, make_preferences


def test_same_offer_and_criteria_yield_same_six_scores_and_total() -> None:
    criteria = make_criteria()
    offer = make_offer()
    first = score_offer(offer, criteria)
    second = score_offer(offer, criteria)
    assert first == second
    assert first == FitScore(
        stack=100,
        seniority=100,
        modality_location=100,
        salary=100,
        company_confidence=50,
        size=100,
        total=95,
    )


def test_stack_formula_examples() -> None:
    none_required = make_criteria(
        preferences=make_preferences(required_technologies=()),
    )
    assert score_offer(make_offer(technologies=("java",)), none_required).stack == 100

    half = make_criteria(
        preferences=make_preferences(required_technologies=("python", "sql")),
    )
    assert score_offer(make_offer(technologies=("Python",)), half).stack == 50
    extra = make_offer(technologies=("python", "sql", "rust"))
    assert score_offer(extra, half).stack == 100

    title_only = make_criteria(
        preferences=make_preferences(required_technologies=("python",)),
    )
    assert (
        score_offer(
            make_offer(title="Python Developer", technologies=()),
            title_only,
        ).stack
        == 100
    )


def test_seniority_band_distance() -> None:
    criteria = make_criteria(preferences=make_preferences(desired_seniority="mid"))
    assert score_offer(make_offer(seniority="middle"), criteria).seniority == 100
    assert score_offer(make_offer(seniority="junior"), criteria).seniority == 50
    assert score_offer(make_offer(seniority="intern"), criteria).seniority == 0
    assert (
        score_offer(make_offer(seniority=None, title="Engineer"), criteria).seniority
        == 40
    )


def test_modality_location_salary_company_size_formulas() -> None:
    criteria = make_criteria(
        trusted_companies=("acme",),
        untrusted_companies=("evil corp",),
    )
    remote = make_offer(modality="remote", location="")
    assert score_offer(remote, criteria).modality_location == 100

    onsite_ok = make_offer(modality="hybrid", location="Madrid office")
    assert score_offer(onsite_ok, criteria).modality_location == 100

    onsite_bad = make_offer(modality="onsite", location="Berlin")
    assert score_offer(onsite_bad, criteria).modality_location == 0

    no_salary = make_offer(salary_minimum=None, salary_maximum=None)
    assert score_offer(no_salary, criteria).salary == 100
    penalize = make_criteria(
        preferences=make_preferences(missing_salary_does_not_penalize=False),
    )
    assert score_offer(no_salary, penalize).salary == 50

    too_low = make_offer(salary_minimum=10000, salary_maximum=20000)
    assert score_offer(too_low, criteria).salary == 0
    too_high = make_offer(salary_minimum=90000, salary_maximum=120000)
    assert score_offer(too_high, criteria).salary == 70

    assert score_offer(make_offer(company="Acme"), criteria).company_confidence == 100
    assert (
        score_offer(make_offer(company="Evil Corp"), criteria).company_confidence == 0
    )
    assert score_offer(make_offer(company="Other"), criteria).company_confidence == 50

    empty_trust = make_criteria()
    assert score_offer(make_offer(company="Acme"), empty_trust).company_confidence == 50

    assert score_offer(make_offer(size="51-200"), criteria).size == 100
    assert score_offer(make_offer(size=None), criteria).size == 50
    assert score_offer(make_offer(size="10000+"), criteria).size == 0
    no_pref = make_criteria(preferences=make_preferences(preferred_sizes=()))
    assert score_offer(make_offer(size="10000+"), no_pref).size == 50
