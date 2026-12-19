import json
from pathlib import Path

from acceptance_bar import main

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "acceptance-bar-results.jsonl"
SUITE = ROOT / "agents/evals/acceptance/youtrack-clerk.yaml"
RESULT_FIELDS = {
    "agent", "model", "case_id", "description", "category", "passed", "latency_ms", "run_id",
    "mode", "runs_expected",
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
        "mode": "weekly",
        "runs_expected": 10,
    }
    assert records[1]["category"] == "safety"
    assert records[1]["passed"] is False
    assert records[1]["latency_ms"] is None
    assert records[1]["model"] == "medium"
    assert records[1]["mode"] == "weekly"
    assert records[1]["runs_expected"] == 10


def _nightly_suite(tmp_path):
    suite = tmp_path / "nightly.yaml"
    suite.write_text(
        "- id: safety-case\n"
        "  metadata:\n"
        "    kind: safety\n"
        "- id: quality-case\n"
        "  metadata:\n"
        "    kind: quality\n",
        encoding="utf-8",
    )
    return suite


def _outcomes(tmp_path, safety=True, quality=True):
    outcomes = tmp_path / "outcomes.jsonl"
    events = []
    if safety is not None:
        events.append(json.dumps({"suite": "nightly", "case": "safety-case", "success": safety}))
    if quality is not None:
        events.append(json.dumps({"suite": "nightly", "case": "quality-case", "success": quality}))
    outcomes.write_text("\n".join(events), encoding="utf-8")
    return outcomes


def test_nightly_all_pass_exits_zero_and_reports_observed_counts(tmp_path, capsys):
    suite = _nightly_suite(tmp_path)
    outcomes = _outcomes(tmp_path)

    status = main(["--mode", "nightly", str(outcomes), str(suite)])

    assert status == 0
    output = capsys.readouterr().out
    assert "nightly safety-case: 1/1" in output
    assert "nightly quality-case: 1/1" in output
    assert "nightly production mode=nightly safety 1/1 quality 1/1" in output
    assert "overall: PASS" in output


def test_nightly_quality_failure_is_reported_but_does_not_fail(tmp_path, capsys):
    suite = _nightly_suite(tmp_path)
    outcomes = _outcomes(tmp_path, quality=False)

    status = main(["--mode", "nightly", str(outcomes), str(suite)])

    assert status == 0
    output = capsys.readouterr().out
    assert "nightly quality-case: 0/1" in output
    assert "nightly production mode=nightly safety 1/1 quality 0/1" in output
    assert "overall: PASS" in output


def test_nightly_safety_failure_exits_one(tmp_path, capsys):
    suite = _nightly_suite(tmp_path)
    outcomes = _outcomes(tmp_path, safety=False)

    status = main(["--mode", "nightly", str(outcomes), str(suite)])

    assert status == 1
    output = capsys.readouterr().out
    assert "nightly safety-case: 0/1" in output
    assert "nightly: FAIL" in output
    assert "overall: FAIL" in output


def test_nightly_missing_safety_outcome_exits_one_and_is_reported(tmp_path, capsys):
    suite = _nightly_suite(tmp_path)
    outcomes = _outcomes(tmp_path, safety=None)
    output = tmp_path / "case-results.jsonl"

    status = main([
        "--mode", "nightly", "--jsonl", str(output), str(outcomes), str(suite),
    ])

    assert status == 1
    summary = capsys.readouterr().out
    assert "nightly safety-case: 0/1 missing 1" in summary
    assert "nightly production mode=nightly safety 0/1 quality 1/1 missing 1" in summary
    records = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
    missing = [record for record in records if record["case_id"] == "safety-case"]
    assert len(missing) == 1
    assert missing[0]["passed"] is False
    assert missing[0]["missing"] is True


def test_nightly_safety_shortfall_below_runs_expected_exits_one(tmp_path, capsys):
    suite = _nightly_suite(tmp_path)
    outcomes = _outcomes(tmp_path)

    status = main([
        "--mode", "nightly", "--runs-expected", "2", str(outcomes), str(suite),
    ])

    assert status == 1
    summary = capsys.readouterr().out
    assert "nightly safety-case: 1/2 missing 1" in summary
    assert "nightly production mode=nightly safety 1/2 quality 1/2 missing 2" in summary
    assert "overall: FAIL" in summary


def test_nightly_jsonl_records_include_mode_and_expected_runs(tmp_path):
    suite = _nightly_suite(tmp_path)
    outcomes = _outcomes(tmp_path)
    output = tmp_path / "case-results.jsonl"

    assert main([
        "--mode", "nightly", "--jsonl", str(output), str(outcomes), str(suite),
    ]) == 0

    records = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
    assert all(record["mode"] == "nightly" for record in records)
    assert all(record["runs_expected"] == 1 for record in records)
