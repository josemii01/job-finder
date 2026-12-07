from job_finder.domain.models import Offer

_EXAMPLE_OFFERS: tuple[Offer, ...] = (
    Offer(
        id="sample-1",
        title="Python developer",
        description="APIs",
        company="Acme",
        technologies=("python",),
        languages=("en",),
        seniority="mid",
        modality="remote",
        location="Madrid, Spain",
        salary_minimum=50000,
        salary_maximum=70000,
        size="51-200",
    ),
    Offer(
        id="sample-2",
        title="Backend engineer",
        description="Services",
        company="Beta",
        technologies=("python",),
        languages=("en",),
        seniority="mid",
        modality="hybrid",
        location="Madrid",
        salary_minimum=55000,
        salary_maximum=75000,
        size="51-200",
    ),
)


class InMemoryOfferSource:
    def __init__(self, offers: tuple[Offer, ...] | None = None) -> None:
        self._offers = offers if offers is not None else _EXAMPLE_OFFERS

    def collect(self) -> tuple[Offer, ...]:
        return self._offers
