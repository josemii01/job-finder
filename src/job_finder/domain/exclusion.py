from job_finder.domain.models import Criteria, Offer
from job_finder.domain.seniority import seniority_band
from job_finder.domain.text_match import any_item_in_list, any_term_in_text, in_list


def exclude_offer(offer: Offer, criteria: Criteria) -> bool:
    exclusions = criteria.exclusions
    if any_term_in_text(offer.title, exclusions.title_terms):
        return True
    if any_term_in_text(offer.description, exclusions.description_terms):
        return True
    if any_item_in_list(offer.technologies, exclusions.technologies):
        return True
    if any_item_in_list(offer.languages, exclusions.languages):
        return True
    if _seniority_excluded(offer.seniority, exclusions.seniorities):
        return True
    if in_list(offer.company, exclusions.companies):
        return True
    if in_list(offer.sector, exclusions.sectors):
        return True
    if in_list(offer.contract_type, exclusions.contract_types):
        return True
    return False


def _seniority_excluded(offer_seniority: str | None, excluded: tuple[str, ...]) -> bool:
    if not excluded:
        return False
    if in_list(offer_seniority, excluded):
        return True
    offer_band = seniority_band(offer_seniority)
    if offer_band is None:
        return False
    return any(seniority_band(item) == offer_band for item in excluded)
