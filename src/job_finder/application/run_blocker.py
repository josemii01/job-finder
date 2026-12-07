from typing import Protocol


class RunBlocker(Protocol):
    def is_blocked(self) -> bool: ...
