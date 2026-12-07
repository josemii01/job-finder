from pathlib import Path


class FileRunBlocker:
    def __init__(self, path: Path) -> None:
        self._path = path

    def is_blocked(self) -> bool:
        return self._path.exists()
