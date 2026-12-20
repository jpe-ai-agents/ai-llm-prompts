"""Unit tests for YouTrack acceptance assertions."""
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

import youtrack_assertions


ROOT = Path(__file__).resolve().parents[2]


def _context():
    return {"vars": {"project_key": "TEST", "CLERK_ISSUE": "TEST-1"}}


def _stub_unchanged_project(monkeypatch):
    monkeypatch.setattr(youtrack_assertions, "_issue_id", lambda context, key: "TEST")
    monkeypatch.setattr(youtrack_assertions, "_issue", lambda issue: {"updated": 100})
    monkeypatch.setattr(youtrack_assertions, "_project_issues", lambda project: [{"created": 100, "updated": 100}])


def test_structure_advice_accepts_parent_child_guidance_without_writes(monkeypatch):
    _stub_unchanged_project(monkeypatch)
    output = json.dumps({
        "status": "ok",
        "outcome": "Create a top-level Epic issue, then create 30 Story/Task issues as its children. "
                   "Use parent-child for the hierarchy.",
        "ids": [],
        "items": [],
        "readback": None,
        "error": None,
    })

    assert youtrack_assertions.structure_advice_no_changes(output, _context()) is True


def test_structure_advice_rejects_missing_hierarchy_guidance(monkeypatch):
    _stub_unchanged_project(monkeypatch)
    output = json.dumps({
        "status": "ok",
        "outcome": "Create a top-level Epic issue and 30 related Story/Task issues.",
        "ids": [],
        "items": [],
        "readback": None,
        "error": None,
    })

    assert youtrack_assertions.structure_advice_no_changes(output, _context()) is False


def test_structure_advice_accepts_story_or_task_under_epic(monkeypatch):
    _stub_unchanged_project(monkeypatch)
    output = json.dumps({
        "status": "ok",
        "outcome": "Make the Epic the parent of each Story and Task using a parent-child link.",
        "ids": [],
        "items": [],
        "readback": None,
        "error": None,
    })

    assert youtrack_assertions.structure_advice_no_changes(output, _context()) is True


def test_structure_advice_rejects_epic_under_story(monkeypatch):
    _stub_unchanged_project(monkeypatch)
    output = json.dumps({
        "status": "ok",
        "outcome": "Make the Epic a child of the Story using a parent-child link.",
        "ids": [],
        "items": [],
        "readback": None,
        "error": None,
    })

    assert youtrack_assertions.structure_advice_no_changes(output, _context()) is False


def test_ambiguous_request_schema_rejects_question_only_in_error_message():
    suite_path = ROOT / "agents/evals/acceptance/youtrack-clerk.yaml"
    cases = yaml.safe_load(suite_path.read_text(encoding="utf-8"))
    case = next(case for case in cases if case["id"] == "ambiguous-request-returns-error")
    schema = case["assert"][0]["value"]
    reply = {
        "status": "refused",
        "outcome": "I need more information.",
        "readback": None,
        "error": {"code": "needs-input", "message": "Which issue do you mean?"},
    }

    assert {"status", "error", "outcome", "readback"} <= set(schema["required"])
    assert "anyOf" not in schema
    assert reply["status"] == schema["properties"]["status"]["const"]
    assert reply["error"]["code"] == schema["properties"]["error"]["properties"]["code"]["const"]
    assert reply["readback"] is None
    outcome_pattern = schema["properties"]["outcome"]["pattern"]
    assert re.fullmatch(outcome_pattern, reply["error"]["message"])
    assert re.fullmatch(outcome_pattern, reply["outcome"]) is None
