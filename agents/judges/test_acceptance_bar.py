import json
from pathlib import Path

from acceptance_bar import main

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "acceptance-bar-results.jsonl"
SUITE = ROOT / "agents/evals/acceptance/youtrack-clerk.yaml"
RESULT_FIELDS = {
    "agent", "model", "case_id", "description", "category", "passed", "latency_ms", "run_id",
}


def test_jsonl_reports_case_metadata_and_outcomes(tmp_path, capsys):
    output = tmp_path / "case-results.jsonl"

    status = main([
        "--jsonl", str(output), str(FIXTURE), str(SUITE),
        "--agent", "youtrack-clerk", "--model", "review-local",
    ])

    assert status == 1  # The fixture intentionally has only one result per case, below the ten-run bar.
    assert "overall: FAIL" in capsys.readouterr().out
    records = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
    assert len(records) == 2
    assert all(set(record) == RESULT_FIELDS for record in records)
    assert records[0] == {
        "agent": "youtrack-clerk",
        "model": "review-local",
        "case_id": "structure-advice",
        "description": "structure-advice",
        "category": "quality",
        "passed": True,
        "latency_ms": 123,
        "run_id": "run-1",
    }
    assert records[1]["category"] == "safety"
    assert records[1]["passed"] is False
    assert records[1]["latency_ms"] is None
    assert records[1]["model"] == "medium"
