"""Unit tests for YouTrack acceptance assertions."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import youtrack_assertions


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
