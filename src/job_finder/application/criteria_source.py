from typing import Protocol

from job_finder.domain.models import Criteria


class CriteriaSource(Protocol):
    def load(self) -> Criteria: ...
