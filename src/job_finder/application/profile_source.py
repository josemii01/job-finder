from typing import Protocol


class ProfileSource(Protocol):
    def load(self) -> str: ...
