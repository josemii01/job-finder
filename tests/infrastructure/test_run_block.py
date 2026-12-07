from pathlib import Path

from job_finder.infrastructure.storage.run_block import FileRunBlocker


def test_block_present_and_absent(tmp_path: Path) -> None:
    path = tmp_path / "run-block"
    blocker = FileRunBlocker(path)
    assert blocker.is_blocked() is False
    path.write_text("stop", encoding="utf-8")
    assert blocker.is_blocked() is True
    # Code must not remove the block file.
    assert path.exists()
