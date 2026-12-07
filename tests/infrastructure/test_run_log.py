import json
from pathlib import Path

from job_finder.infrastructure.storage.run_log import JsonlRunLogWriter


def test_append_json_line_without_secrets(tmp_path: Path) -> None:
    path = tmp_path / "runs.jsonl"
    writer = JsonlRunLogWriter(path)
    writer.append(
        {
            "started_at": "2026-12-07T12:00:00Z",
            "offers_seen": 3,
            "cookie": "li_at=secret",
            "password": "no",
        }
    )
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) == 1
    payload = json.loads(lines[0])
    assert payload["offers_seen"] == 3
    assert "cookie" not in payload
    assert "password" not in payload
    assert "secret" not in lines[0]
