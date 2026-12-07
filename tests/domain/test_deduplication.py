from job_finder.domain.deduplication import unique_offers
from tests.domain.factories import make_offer


def test_two_offers_with_same_id_keep_one() -> None:
    first = make_offer(id="dup", title="First")
    second = make_offer(id="dup", title="Second")
    other = make_offer(id="other")
    result = unique_offers((first, second, other))
    assert [offer.id for offer in result] == ["dup", "other"]
    assert result[0].title == "First"
