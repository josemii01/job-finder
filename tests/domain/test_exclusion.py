import pytest
from pydantic import ValidationError

from job_finder.domain.exclusion import exclude_offer
from job_finder.domain.models import Exclusions
from tests.domain.factories import make_criteria, make_offer, make_weights


def test_title_exclusion_word_keeps_offer_out() -> None:
    criteria = make_criteria(exclusions=Exclusions(title_terms=("unpaid",)))
    offer = make_offer(title="Unpaid intern Python")
    assert exclude_offer(offer, criteria) is True


def test_offer_without_excluded_title_is_kept() -> None:
    criteria = make_criteria(exclusions=Exclusions(title_terms=("unpaid",)))
    assert exclude_offer(make_offer(), criteria) is False


def test_description_technology_language_and_company_exclusions() -> None:
    criteria = make_criteria(
        exclusions=Exclusions(
            description_terms=("clearance",),
            technologies=("cobol",),
            languages=("de",),
            companies=("evil corp",),
            sectors=("gambling",),
            contract_types=("internship",),
            seniorities=("intern",),
        )
    )
    assert exclude_offer(make_offer(description="Needs security clearance"), criteria)
    assert exclude_offer(make_offer(technologies=("Python", "COBOL")), criteria)
    assert exclude_offer(make_offer(languages=("en", "de")), criteria)
    assert exclude_offer(make_offer(company="Evil Corp"), criteria)
    assert exclude_offer(make_offer(sector="Gambling"), criteria)
    assert exclude_offer(make_offer(contract_type="Internship"), criteria)
    assert exclude_offer(make_offer(seniority="Intern / becario"), criteria)


def test_weights_that_do_not_sum_100_do_not_load() -> None:
    with pytest.raises(ValidationError):
        make_weights(stack=31)
