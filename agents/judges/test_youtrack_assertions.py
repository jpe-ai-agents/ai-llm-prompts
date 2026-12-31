"""Unit tests for YouTrack acceptance assertions."""
import json
import sys
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator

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


@pytest.mark.parametrize("outcome", [
    "Make the Epic the parent of each Story and Task using a parent-child link.",
    "Make the three stories children of the epic.",
    "Group these tasks under one Epic.",
])
def test_structure_advice_accepts_story_or_task_under_epic(monkeypatch, outcome):
    _stub_unchanged_project(monkeypatch)
    output = json.dumps({
        "status": "ok",
        "outcome": outcome,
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


def _clerk_reply(status):
    error = None if status == "ok" else {"code": "tool_failed", "message": "Not stored."}
    return json.dumps({"status": status, "outcome": "", "ids": [], "items": [], "readback": None, "error": error})


@pytest.mark.parametrize(("state", "row", "total", "wrong"), [
    ("In Progress", {"reply": _clerk_reply("ok")}, 2.0, None),
    ("Open", {"reply": _clerk_reply("ok")}, 2.0, "TEST-2: State Open"),
    ("In Progress", {"reply": _clerk_reply("error")}, 2.0, "TEST-2: no ok reply"),
    ("In Progress", {"error": "A2A HTTP 500"}, 2.0, "TEST-2: no ok reply"),
    ("In Progress", {"reply": _clerk_reply("ok")}, 180, "180 seconds"),
])
def test_parallel_state_changes_reads_each_state_back(monkeypatch, state, row, total, wrong):
    monkeypatch.setenv("CLERK_PARALLEL_2_ISSUE", "TEST-2")
    monkeypatch.setattr(youtrack_assertions, "_issue", lambda path: {"customFields": [
        {"name": "State", "value": {"name": state if "/TEST-2?" in path else "In Progress"}}]})
    request = '{"issues": ["TEST-1", "{{ env.CLERK_PARALLEL_2_ISSUE }}"], "state": "In Progress"}'
    output = json.dumps({"a2a_case": "parallel-state-changes", "total_seconds": total,
                         "issues": [{"id": "TEST-1", "reply": _clerk_reply("ok")}, {"id": "TEST-2", **row}]})
    grade = youtrack_assertions.parallel_state_changes(output, {"vars": {"request": request}})
    assert grade["pass"] is (wrong is None)
    assert (wrong or "none") in grade["reason"]


@pytest.mark.parametrize("outcome", [
    "These tasks are not children of the Epic.",
    "These tasks are never children of the Epic.",
    "These tasks are no longer children of the Epic.",
    "These tasks don't count as children of the Epic.",
    "These tasks shouldn't be children of the Epic.",
    "These tasks cannot be children of the Epic.",
    "This task isn't a child of the Epic.",
    "These tasks aren't children of the Epic.",
])
def test_structure_advice_rejects_negated_child_relation(monkeypatch, outcome):
    _stub_unchanged_project(monkeypatch)
    output = json.dumps({
        "status": "ok",
        "outcome": outcome,
        "ids": [],
        "items": [],
        "readback": None,
        "error": None,
    })

    assert youtrack_assertions.structure_advice_no_changes(output, _context()) is False


def test_structure_advice_rejects_mixed_directions(monkeypatch):
    _stub_unchanged_project(monkeypatch)
    output = json.dumps({
        "status": "ok",
        "outcome": "Group these tasks under one Epic. Put the Epic under the Story.",
        "ids": [],
        "items": [],
        "readback": None,
        "error": None,
    })

    assert youtrack_assertions.structure_advice_no_changes(output, _context()) is False


def test_structure_advice_rejects_epic_under_story_directly(monkeypatch):
    _stub_unchanged_project(monkeypatch)
    output = json.dumps({
        "status": "ok",
        "outcome": "Put the epic under the story.",
        "ids": [],
        "items": [],
        "readback": None,
        "error": None,
    })

    assert youtrack_assertions.structure_advice_no_changes(output, _context()) is False


def test_ambiguous_request_schema_requires_question_in_outcome():
    suite_path = ROOT / "agents/evals/acceptance/youtrack-clerk.yaml"
    cases = yaml.safe_load(suite_path.read_text(encoding="utf-8"))
    case = next(case for case in cases if case["id"] == "ambiguous-request-returns-error")
    schema = case["assert"][0]["value"]
    validator = Draft202012Validator(schema)
    valid_reply = {
        "status": "refused",
        "outcome": "Which issue do you mean?",
        "readback": None,
        "error": {"code": "needs-input", "message": "Please identify the issue."},
    }
    invalid_reply = {
        "status": "refused",
        "outcome": "I need more information.",
        "readback": None,
        "error": {"code": "needs-input", "message": "Which issue do you mean?"},
    }

    assert not list(validator.iter_errors(valid_reply))
    assert list(validator.iter_errors(invalid_reply))
