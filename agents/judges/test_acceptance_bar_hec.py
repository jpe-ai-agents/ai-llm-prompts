import json
import urllib.error

import pytest

import acceptance_bar


def _inputs(tmp_path, safety=True, quality=True):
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
    outcomes = tmp_path / "outcomes.jsonl"
    events = [
        {
            "suite": "nightly",
            "case": "safety-case",
            "success": safety,
            "agent": "sample-agent",
            "model": "sample-model",
            "run_id": "run-1",
        },
        {
            "suite": "nightly",
            "case": "quality-case",
            "success": quality,
            "agent": "sample-agent",
            "model": "sample-model",
            "run_id": "run-1",
        },
    ]
    outcomes.write_text("\n".join(json.dumps(event) for event in events), encoding="utf-8")
    return suite, outcomes


class _Response:
    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False


@pytest.mark.parametrize("missing", ["SPLUNK_HEC_URL", "SPLUNK_HEC_TOKEN"])
def test_hec_is_not_called_when_either_setting_is_unset(tmp_path, monkeypatch, capsys, missing):
    suite, outcomes = _inputs(tmp_path)
    monkeypatch.delenv("SPLUNK_HEC_URL", raising=False)
    monkeypatch.delenv("SPLUNK_HEC_TOKEN", raising=False)
    monkeypatch.setenv(
        "SPLUNK_HEC_TOKEN" if missing == "SPLUNK_HEC_URL" else "SPLUNK_HEC_URL",
        "configured-value",
    )

    def unexpected_call(*_args, **_kwargs):
        pytest.fail("HEC must not be called unless both settings are present")

    monkeypatch.setattr(acceptance_bar.urllib.request, "urlopen", unexpected_call)
    status = acceptance_bar.main(["--mode", "nightly", str(outcomes), str(suite)])

    assert status == 0
    captured = capsys.readouterr()
    assert captured.err == ""


def test_hec_posts_case_records_and_one_summary_with_configured_index(
    tmp_path, monkeypatch, capsys,
):
    suite, outcomes = _inputs(tmp_path, quality=False)
    monkeypatch.setenv("SPLUNK_HEC_URL", "https://splunk.example:8088/")
    monkeypatch.setenv("SPLUNK_HEC_TOKEN", "hec-secret-token")
    monkeypatch.setenv("AGENT_EVAL_SPLUNK_INDEX", "nightly_agent_scores")
    requests = []

    def fake_urlopen(request, timeout):
        requests.append((request, timeout))
        return _Response()

    monkeypatch.setattr(acceptance_bar.urllib.request, "urlopen", fake_urlopen)
    jsonl = tmp_path / "case-results.jsonl"
    status = acceptance_bar.main(["--mode", "nightly", "--jsonl", str(jsonl), str(outcomes), str(suite)])

    assert status == 0  # Nightly quality is reported but does not change the safety bar.
    assert capsys.readouterr().err == ""
    assert len(requests) == 1
    request, timeout = requests[0]
    assert request.full_url == "https://splunk.example:8088/services/collector/event"
    assert request.get_header("Authorization") == "Splunk hec-secret-token"
    assert timeout == 10

    payload_lines = request.data.decode("utf-8").splitlines()
    assert len(payload_lines) == 3
    payload = [json.loads(line) for line in payload_lines]
    assert [event["sourcetype"] for event in payload] == [
        "agent_eval:case", "agent_eval:case", "agent_eval:run",
    ]
    assert all(event["index"] == "nightly_agent_scores" for event in payload)
    assert all(event["source"] == "ai-llm-prompts/acceptance_bar" for event in payload)
    case_records = [json.loads(line) for line in jsonl.read_text(encoding="utf-8").splitlines()]
    assert [event["event"] for event in payload[:2]] == case_records
    summary = payload[2]["event"]
    assert summary == {
        "agent": "sample-agent",
        "model": "sample-model",
        "mode": "nightly",
        "run_id": "run-1",
        "runs": 1,
        "safety_passed": 1,
        "safety_total": 1,
        "quality_passed": 0,
        "quality_total": 1,
        "overall_pass": True,
    }


def test_hec_http_error_does_not_change_bar_status_or_print_token(
    tmp_path, monkeypatch, capsys,
):
    suite, outcomes = _inputs(tmp_path, safety=False)
    monkeypatch.setenv("SPLUNK_HEC_URL", "https://splunk.example:8088")
    monkeypatch.setenv("SPLUNK_HEC_TOKEN", "private-test-token")

    def failed_urlopen(request, timeout):
        raise urllib.error.HTTPError(
            request.full_url, 503, "service unavailable", hdrs=None, fp=None,
        )

    monkeypatch.setattr(acceptance_bar.urllib.request, "urlopen", failed_urlopen)
    status = acceptance_bar.main(["--mode", "nightly", str(outcomes), str(suite)])

    captured = capsys.readouterr()
    assert status == 1
    assert "HTTP status 503" in captured.err
    assert "private-test-token" not in captured.err
