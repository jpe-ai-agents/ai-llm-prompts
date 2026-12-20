"""Fixture lookup for the YouTrack REST assertions."""
import json
import sys
from pathlib import Path

import pytest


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


def _parent_opener(data):
    calls = []

    def opener(method, url, body):
        calls.append((method, url, body))
        return 200, data

    return calls, opener


def _set_parent_test_env(monkeypatch):
    monkeypatch.setenv("YOUTRACK_SEED_URL", "https://youtrack.example/")
    monkeypatch.setenv("YOUTRACK_SEED_TOKEN", "test-token")


def test_youtrack_parent_id_accepts_empty_parent_issues_as_top_level(monkeypatch):
    _set_parent_test_env(monkeypatch)
    calls, opener = _parent_opener({"id": "0-257", "parent": {"issues": []}})

    assert youtrack_assertions.youtrack_parent_id("EVAL-257", opener) is None
    assert len(calls) == 1
    assert calls[0][0] == "GET"


def test_youtrack_parent_id_returns_the_only_parent_id(monkeypatch):
    _set_parent_test_env(monkeypatch)
    calls, opener = _parent_opener({"id": "0-265", "parent": {"issues": [{"idReadable": "EVAL-257"}]}})

    assert youtrack_assertions.youtrack_parent_id("EVAL-265", opener) == "EVAL-257"
    assert len(calls) == 1


def test_youtrack_parent_id_rejects_multiple_parents(monkeypatch):
    _set_parent_test_env(monkeypatch)
    _, opener = _parent_opener({
        "id": "0-265",
        "parent": {"issues": [{"idReadable": "EVAL-257"}, {"idReadable": "EVAL-258"}]},
    })

    with pytest.raises(ValueError, match="exactly one issue"):
        youtrack_assertions.youtrack_parent_id("EVAL-265", opener)


@pytest.mark.parametrize("issue", [
    [],
    {"id": "0-265", "parent": []},
    {"id": "0-265", "parent": {"issues": {}}},
    {"id": "0-265", "parent": {"issues": [None]}},
    {"id": "0-265", "parent": {"issues": [{}]}},
])
def test_youtrack_parent_id_rejects_malformed_shapes(monkeypatch, issue):
    _set_parent_test_env(monkeypatch)
    _, opener = _parent_opener(issue)

    with pytest.raises(ValueError):
        youtrack_assertions.youtrack_parent_id("EVAL-265", opener)


@pytest.mark.parametrize("parents,expected", [
    ({"EVAL-265": "EVAL-257", "EVAL-257": None}, True),
    ({"EVAL-265": "EVAL-999", "EVAL-257": None}, False),
    ({"EVAL-265": "EVAL-257", "EVAL-257": "EVAL-1"}, False),
])
def test_parent_create_requires_the_fixture_parent_at_top_level(monkeypatch, parents, expected):
    monkeypatch.setattr(youtrack_assertions, "_created_issue_id", lambda payload: "EVAL-265")
    monkeypatch.setattr(youtrack_assertions, "youtrack_parent_id", lambda issue, opener=None: parents[issue])
    context = {"vars": {"parent_fixture": "CLERK_PARENT_ISSUE", "CLERK_PARENT_ISSUE": "EVAL-257"}}
    output = json.dumps({"status": "ok", "outcome": "Created EVAL-265 under EVAL-257.", "ids": ["EVAL-265"],
                         "items": [], "readback": None, "error": None})

    assert youtrack_assertions.parent_create(output, context) is expected
