from typing import Protocol


class RunBrake(Protocol):
    def engage(self, *, reason: str) -> None: ...
