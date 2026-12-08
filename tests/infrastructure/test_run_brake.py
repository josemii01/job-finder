from pathlib import Path

import pytest

from job_finder.infrastructure.storage.run_block import FileRunBrake
from job_finder.shared.errors import DomainError


def test_engage_creates_run_block_and_raises(tmp_path: Path) -> None:
    path = tmp_path / "data" / "run-block"
    brake = FileRunBrake(path)
    with pytest.raises(DomainError) as exc_info:
        brake.engage(reason="captcha detected")
    assert exc_info.value.code == "run.risk"
    assert path.is_file()
