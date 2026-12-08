import random
from collections.abc import Callable


def human_pause(
    sleep: Callable[[float], None],
    *,
    minimum_seconds: float = 0.4,
    maximum_seconds: float = 1.2,
) -> None:
    seconds = random.uniform(minimum_seconds, maximum_seconds)
    sleep(seconds)
