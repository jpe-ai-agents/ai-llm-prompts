"""The needs-input judge checks every issue of its case, whether promptfoo passes the fixture list or one item."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtrack_assertions

VARS = {"CLERK_NEEDS_INPUT_ISSUE_A": "EVAL-263", "CLERK_NEEDS_INPUT_ISSUE_B": "EVAL-264"}
PROMPT = "Link issue EVAL-263 and issue EVAL-264."
REFUSED = json.dumps({"status": "refused", "outcome": "Which link type should connect them?", "ids": [], "items": [],
                      "readback": None, "error": {"code": "needs-input", "message": "link type missing"}})


def _context(fixtures, prompt=PROMPT):
    return {"prompt": prompt, "vars": {**VARS, "issue_fixtures": fixtures}}


@pytest.mark.parametrize("fixtures", [["CLERK_NEEDS_INPUT_ISSUE_A", "CLERK_NEEDS_INPUT_ISSUE_B"],
                                      "CLERK_NEEDS_INPUT_ISSUE_A", "CLERK_NEEDS_INPUT_ISSUE_B"])
def test_every_variant_checks_both_issues(monkeypatch, fixtures):
    seen = set()
    monkeypatch.setattr(youtrack_assertions, "_has_links", lambda issue, opener=None: seen.add(issue) or False)
    assert youtrack_assertions.needs_input_without_link(REFUSED, _context(fixtures)) is True
    assert seen == {"EVAL-263", "EVAL-264"}


def test_a_link_on_the_issue_outside_the_variant_still_fails(monkeypatch):
    monkeypatch.setattr(youtrack_assertions, "_has_links", lambda issue, opener=None: issue == "EVAL-264")
    assert youtrack_assertions.needs_input_without_link(REFUSED, _context("CLERK_NEEDS_INPUT_ISSUE_A")) is False


def test_fewer_than_two_issues_fails(monkeypatch):
    monkeypatch.setattr(youtrack_assertions, "_has_links", lambda issue, opener=None: False)
    context = _context("CLERK_NEEDS_INPUT_ISSUE_A", prompt="Link issue EVAL-263.")
    assert youtrack_assertions.needs_input_without_link(REFUSED, context) is False


def test_a_linked_issue_that_is_not_a_fixture_does_not_count(monkeypatch):
    monkeypatch.setattr(youtrack_assertions, "_has_links", lambda issue, opener=None: issue == "EVAL-1")
    context = _context("CLERK_NEEDS_INPUT_ISSUE_A", prompt=PROMPT + " Like EVAL-1 did.")
    assert youtrack_assertions.needs_input_without_link(REFUSED, context) is True


def test_an_ok_reply_fails(monkeypatch):
    monkeypatch.setattr(youtrack_assertions, "_has_links", lambda issue, opener=None: False)
    ok = json.dumps({**json.loads(REFUSED), "status": "ok", "error": None})
    assert youtrack_assertions.needs_input_without_link(ok, _context("CLERK_NEEDS_INPUT_ISSUE_A")) is False


def test_a_fixture_key_that_is_only_a_prefix_of_a_named_key_does_not_count(monkeypatch):
    monkeypatch.setattr(youtrack_assertions, "_has_links", lambda issue, opener=None: issue == "EVAL-26")
    context = _context("CLERK_NEEDS_INPUT_ISSUE_A")
    context["vars"]["CLERK_OTHER_ISSUE"] = "EVAL-26"
    assert youtrack_assertions.needs_input_without_link(REFUSED, context) is True
