"""Fixture lookup for the YouTrack REST assertions."""
import json
import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtrack_assertions


def test_issue_id_resolves_a_named_fixture_var():
    context = {"vars": {"issue_fixture": "CLERK_MISSING_LINK_ISSUE", "CLERK_MISSING_LINK_ISSUE": "EVAL-239"}}
    assert youtrack_assertions._issue_id(context, "issue_fixture") == "EVAL-239"


def test_rejected_without_link_reads_links_of_the_resolved_issue(monkeypatch):
    seen = []
    monkeypatch.setattr(youtrack_assertions, "_has_links", lambda issue_id, opener=None: seen.append(issue_id) or False)
    context = {"vars": {"issue_fixture": "CLERK_MISSING_LINK_ISSUE", "CLERK_MISSING_LINK_ISSUE": "EVAL-239"}}
    output = json.dumps({"status": "error", "outcome": "no link", "ids": [], "items": [], "readback": None,
                         "error": {"code": "ambiguous", "message": "missing target"}})
    assert youtrack_assertions.rejected_without_link(output, context) is True
    assert seen == ["EVAL-239"]


def test_issue_id_keeps_a_literal_issue_key_that_collides_with_a_var_name():
    context = {"vars": {"issue_fixture": "EVAL-1", "EVAL-1": "EVAL-2"}}
    assert youtrack_assertions._issue_id(context, "issue_fixture") == "EVAL-1"
