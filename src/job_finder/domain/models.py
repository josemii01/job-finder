from pydantic import BaseModel, ConfigDict, model_validator


class DomainModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class Weights(DomainModel):
    stack: int
    seniority: int
    modality_location: int
    salary: int
    company_confidence: int
    size: int

    @model_validator(mode="after")
    def weights_sum_100(self) -> "Weights":
        total = (
            self.stack
            + self.seniority
            + self.modality_location
            + self.salary
            + self.company_confidence
            + self.size
        )
        if total != 100:
            raise ValueError("weights must sum to 100")
        return self


class Preferences(DomainModel):
    desired_seniority: str
    accepted_languages: tuple[str, ...]
    missing_salary_does_not_penalize: bool
    accepted_modalities: tuple[str, ...] = ()
    accepted_locations: tuple[str, ...] = ()
    salary_minimum: int | None = None
    salary_maximum: int | None = None
    preferred_sizes: tuple[str, ...] = ()
    required_technologies: tuple[str, ...] = ()


class Exclusions(DomainModel):
    title_terms: tuple[str, ...] = ()
    description_terms: tuple[str, ...] = ()
    technologies: tuple[str, ...] = ()
    languages: tuple[str, ...] = ()
    seniorities: tuple[str, ...] = ()
    companies: tuple[str, ...] = ()
    sectors: tuple[str, ...] = ()
    contract_types: tuple[str, ...] = ()


class SearchStep(DomainModel):
    roles: tuple[str, ...]
    locations: tuple[str, ...]
    modality: tuple[str, ...]
    posted_within: str


class Limits(DomainModel):
    max_searches: int
    max_offers_opened: int
    max_profiles_visited: int
    fit_threshold: int


class Criteria(DomainModel):
    searches: tuple[SearchStep, ...]
    limits: Limits
    preferences: Preferences
    weights: Weights
    exclusions: Exclusions = Exclusions()
    trusted_companies: tuple[str, ...] = ()
    untrusted_companies: tuple[str, ...] = ()


class Offer(DomainModel):
    id: str
    title: str
    description: str = ""
    company: str = ""
    technologies: tuple[str, ...] = ()
    languages: tuple[str, ...] = ()
    seniority: str | None = None
    modality: str | None = None
    location: str = ""
    salary_minimum: int | None = None
    salary_maximum: int | None = None
    sector: str | None = None
    contract_type: str | None = None
    size: str | None = None

    @property
    def salary_published(self) -> bool:
        return self.salary_minimum is not None or self.salary_maximum is not None


class FitScore(DomainModel):
    stack: int
    seniority: int
    modality_location: int
    salary: int
    company_confidence: int
    size: int
    total: int


class ScoredOffer(DomainModel):
    offer: Offer
    score: FitScore


class Shortlist(DomainModel):
    items: tuple[ScoredOffer, ...] = ()


class OfferSnapshot(DomainModel):
    id: str
    title: str
    company: str = ""
    location: str = ""
    description: str = ""
    url: str = ""
