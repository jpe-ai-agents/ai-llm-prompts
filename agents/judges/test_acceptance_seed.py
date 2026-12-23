"""Tests for the acceptance seed fixture loader."""
import json
from pathlib import Path

import pytest
import yaml

import acceptance_seed
import youtrack_assertions
from acceptance_seed import seed, teardown


ROOT = Path(__file__).resolve().parents[2]


def _write_seed(directory, steps, suite="suite"):
    path = directory / f"{suite}.yaml"
    path.write_text(yaml.safe_dump(steps, sort_keys=False), encoding="utf-8")
    return path


def _fake(responses):
    calls = []

    def opener(method, url, body):
        calls.append((method, url, body))
        return responses.pop(0)

    return calls, opener


def test_youtrack_tag_create_posts_run_tag_and_strips_trailing_slash(capsys):
    calls, opener = _fake([(200, {"id": "tag-7", "name": "clerk-acceptance-run-7"})])
    acceptance_seed.youtrack_tag("create", "run-7", "https://youtrack.example/", "marker", opener)
    assert calls == [("POST", "https://youtrack.example/api/tags?fields=id,name",
                      {"name": "clerk-acceptance-run-7"})]
    assert capsys.readouterr().out == "seed youtrack-clerk run-7: tag created\n"


def test_youtrack_close_issue_creates_probe_in_exact_project():
    calls, opener = _fake([
        (200, [{"id": "0-1", "shortName": "ACCX"}, {"id": "0-2", "shortName": "ACC"}]),
        (200, {"idReadable": "ACC-9"}),
        (200, None),
    ])
    key = acceptance_seed.youtrack_close_issue("run-7", "https://youtrack.example/", "marker", "ACC", opener)
    assert key == "ACC-9"
    assert calls[1] == ("POST", "https://youtrack.example/api/issues?fields=idReadable",
                        {"project": {"id": "0-2"}, "summary": "clerk close probe run-7"})
    assert calls[2] == ("POST", "https://youtrack.example/api/commands?fields=issues(idReadable)",
                        {"query": "tag clerk-acceptance-run-7", "issues": [{"idReadable": "ACC-9"}]})


def test_youtrack_close_issue_rejects_unknown_project():
    calls, opener = _fake([(200, [{"id": "0-1", "shortName": "OTHER"}])])
    with pytest.raises(ValueError, match="exactly one"):
        acceptance_seed.youtrack_close_issue("run-7", "https://youtrack.example", "marker", "ACC", opener)
    assert len(calls) == 1


def test_youtrack_parent_id_reads_parent_from_issue_rest(monkeypatch):
    monkeypatch.setenv("YOUTRACK_SEED_URL", "https://youtrack.example/")
    monkeypatch.setenv("YOUTRACK_SEED_TOKEN", "marker")
    calls, opener = _fake([(200, {
        "id": "2-22", "idReadable": "ACC-22",
        "parent": {"issues": [{"id": "2-11", "idReadable": "ACC-11"}]},
    })])
    assert youtrack_assertions.youtrack_parent_id("ACC-22", opener) == "ACC-11"
    assert calls[0][0] == "GET"
    assert calls[0][1].startswith("https://youtrack.example/api/issues/ACC-22?")
    assert calls[0][2] is None


def test_youtrack_parent_id_returns_none_for_unparented_issue(monkeypatch):
    monkeypatch.setenv("YOUTRACK_SEED_URL", "https://youtrack.example")
    monkeypatch.setenv("YOUTRACK_SEED_TOKEN", "marker")
    calls, opener = _fake([(200, {"id": "2-22", "parent": None})])
    assert youtrack_assertions.youtrack_parent_id("ACC-22", opener) is None
    assert len(calls) == 1


def test_youtrack_seed_issues_creates_unique_run_fixtures_in_exact_project():
    project = (200, [{"id": "0-1", "shortName": "ACCX"}, {"id": "0-2", "shortName": "ACC"}])
    created = [(200, {"idReadable": f"ACC-{number}"}) for number in range(10, 10 + len(acceptance_seed.YOUTRACK_ISSUE_SUMMARIES))]
    responses = [project]
    for response in created:
        responses.extend([response, (200, None)])
    calls, opener = _fake(responses)
    fixtures = acceptance_seed.youtrack_seed_issues("run-7", "https://youtrack.example/", "marker", "ACC", opener)
    assert fixtures["CLERK_RUN_ISSUE_SUMMARY"] == "clerk acceptance fixture run-7"
    assert isinstance(fixtures["CLERK_RUN_STARTED_MS"], int)
    assert [fixtures[name] for name in acceptance_seed.YOUTRACK_ISSUE_SUMMARIES] == [
        f"ACC-{number}" for number in range(10, 10 + len(acceptance_seed.YOUTRACK_ISSUE_SUMMARIES))]
    assert len(calls) == 2 * len(acceptance_seed.YOUTRACK_ISSUE_SUMMARIES) + 1
    assert calls[0] == ("GET", "https://youtrack.example/api/admin/projects?fields=id,shortName&$top=1000", None)
    for index, (name, call) in enumerate(zip(acceptance_seed.YOUTRACK_ISSUE_SUMMARIES, created)):
        create_call, tag_call = calls[1 + 2 * index:3 + 2 * index]
        issue_id = call[1]["idReadable"]
        assert create_call == ("POST", "https://youtrack.example/api/issues?fields=idReadable",
                               {"project": {"id": "0-2"}, "summary":
                                acceptance_seed.YOUTRACK_ISSUE_SUMMARIES[name].format(run_id="run-7")})
        assert tag_call == ("POST", "https://youtrack.example/api/commands?fields=issues(idReadable)",
                            {"query": "tag clerk-acceptance-run-7", "issues": [{"idReadable": issue_id}]})


def test_youtrack_seed_issues_rejects_failed_tag_command_with_fixture_name():
    calls, opener = _fake([
        (200, [{"id": "0-2", "shortName": "ACC"}]),
        (200, {"idReadable": "ACC-10"}),
        (403, None),
    ])
    with pytest.raises(ValueError, match="CLERK_RUN_ISSUE status 403"):
        acceptance_seed.youtrack_seed_issues("run-7", "https://youtrack.example", "marker", "ACC", opener)
    assert calls[-1] == ("POST", "https://youtrack.example/api/commands?fields=issues(idReadable)",
                         {"query": "tag clerk-acceptance-run-7", "issues": [{"idReadable": "ACC-10"}]})


def test_youtrack_teardown_sets_run_issues_done_and_deletes_only_run_tag():
    fixtures = {name: f"ACC-{index}" for index, name in enumerate(acceptance_seed.YOUTRACK_ISSUE_SUMMARIES, 1)}
    responses = [(200, None)] * len(fixtures) + [
        (200, [{"id": "tag-old", "name": "clerk-acceptance-run-7-extra"},
               {"id": "tag-run", "name": "clerk-acceptance-run-7"}]),
        (204, None),
    ]
    calls, opener = _fake(responses)
    acceptance_seed.youtrack_teardown_issues(fixtures, "run-7", "https://youtrack.example/", "marker", opener)
    issue_calls = calls[:len(fixtures)]
    assert all(method == "POST" and url.endswith("/api/commands?fields=issues(idReadable)")
               and body == {"query": "tag clerk-acceptance-run-7 State: Done",
                            "issues": [{"idReadable": fixtures[name]}]}
               for (method, url, body), name in zip(issue_calls, fixtures))
    assert calls[-2:] == [
        ("GET", "https://youtrack.example/api/tags?fields=id,name&$top=1000", None),
        ("DELETE", "https://youtrack.example/api/tags/tag-run", None),
    ]


def test_youtrack_teardown_rejects_incomplete_fixture_mapping():
    calls, opener = _fake([])
    with pytest.raises(ValueError, match="missing per-run issues"):
        acceptance_seed.youtrack_teardown_issues({}, "run-7", "https://youtrack.example", "marker", opener)
    assert calls == []


def test_youtrack_tag_create_rejects_non_200_status():
    calls, opener = _fake([(201, {"id": "tag-7"})])
    with pytest.raises(ValueError, match="status 201"):
        acceptance_seed.youtrack_tag("create", "run-7", "https://youtrack.example", "marker", opener)
    assert calls[0][0] == "POST"


def test_youtrack_tag_delete_only_deletes_exact_name_match():
    calls, opener = _fake([
        (200, [{"id": "tag-1", "name": "clerk-acceptance-run-7-extra"},
              {"id": "tag-7", "name": "clerk-acceptance-run-7"},
              {"id": "tag-2", "name": "other"}]),
        (204, None),
    ])
    acceptance_seed.youtrack_tag("delete", "run-7", "https://youtrack.example", "marker", opener)
    assert calls == [
        ("GET", "https://youtrack.example/api/tags?fields=id,name&$top=1000", None),
        ("DELETE", "https://youtrack.example/api/tags/tag-7", None),
    ]


def test_youtrack_tag_delete_with_no_match_makes_no_delete_call(capsys):
    calls, opener = _fake([(200, [{"id": "tag-1", "name": "another-tag"}])])
    acceptance_seed.youtrack_tag("delete", "run-7", "https://youtrack.example", "marker", opener)
    assert [call[0] for call in calls] == ["GET"]
    assert capsys.readouterr().out == "seed youtrack-clerk run-7: no tag to delete\n"


def test_steps_substitute_run_env_and_saved_ids(tmp_path, capsys):
    _write_seed(tmp_path, [
        {"key": "task", "method": "POST", "path": "/tasks",
         "json": {"title": "seed ${RUN} ${env:X}"}},
        {"method": "PUT", "path": "/tasks/${id:task}",
         "json": {"nested": [{"related": "${id:task}"}], "title": "${RUN}/${env:X}"}},
    ])
    calls, opener = _fake([(201, {"id": 42}), (200, {})])
    assert seed("suite", "run-a", "", "marker", tmp_path, opener,
                {"X": "value"}) == 2
    assert calls[0][2] == {"title": "seed run-a value"}
    assert calls[1][1].endswith("/tasks/42")
    assert calls[1][2] == {"nested": [{"related": 42}], "title": "run-a/value"}
    assert "seed suite run-a: 2 steps" in capsys.readouterr().out


def test_project_placeholder_selects_exact_title_and_rejects_no_match(tmp_path):
    _write_seed(tmp_path, [{"method": "GET", "path": "/projects/${project:INBOX}"}])
    env = {"INBOX": "Exact"}
    hits = [{"id": 1, "title": "Exact copy"}, {"id": 2, "title": "Exact"}]
    calls, opener = _fake([(200, hits), (200, {})])
    seed("suite", "r", "", "marker", tmp_path, opener, env)
    assert calls[1][1].endswith("/projects/2")
    calls, opener = _fake([(200, [{"id": 1, "title": "Other"}])])
    with pytest.raises(ValueError, match="project INBOX must match exactly one"):
        seed("suite", "r", "", "marker", tmp_path, opener, env)


def test_bucket_resolves_kanban_view_and_caches_project(tmp_path):
    _write_seed(tmp_path, [{"method": "POST", "path": "/tasks", "json": {
        "bucket_a": "${bucket:INBOX:Ready}", "bucket_b": "${bucket:INBOX:Ready}"}}])
    responses = [
        (200, [{"id": 5, "title": "Inbox"}]),
        (200, [{"id": 8, "view_kind": "list"}, {"id": 9, "view_kind": "kanban"}]),
        (200, [{"id": 12, "title": "Ready"}]),
        (200, {}),
    ]
    calls, opener = _fake(responses)
    seed("suite", "r", "", "marker", tmp_path, opener, {"INBOX": "Inbox"})
    assert [call[0] for call in calls] == ["GET", "GET", "GET", "POST"]
    assert calls[0][1].endswith("/projects?s=Inbox&per_page=50")
    assert calls[-1][2] == {"bucket_a": 12, "bucket_b": 12}


def test_label_substitutes_run_creates_and_reuses_label(tmp_path):
    _write_seed(tmp_path, [{"method": "POST", "path": "/tasks", "json": {
        "labels": ["${label:triage ${RUN}}", "${label:triage ${RUN}}"]}}])
    calls, opener = _fake([(200, []), (201, {"id": 17}), (200, {})])
    seed("suite", "r-7", "", "marker", tmp_path, opener)
    assert [call[0] for call in calls] == ["GET", "PUT", "POST"]
    assert calls[1][2] == {"title": "triage r-7"}
    assert calls[-1][2] == {"labels": [17, 17]}


def test_date_placeholders_use_injected_utc_time(tmp_path):
    _write_seed(tmp_path, [{"method": "POST", "path": "/tasks", "json": {
        "future": "${date:+7d}", "past": "${date:-2d}"}}])
    calls, opener = _fake([(200, {})])
    seed("suite", "r", "", "marker", tmp_path, opener,
         now=acceptance_seed.datetime(2026, 1, 10, 12, 30, tzinfo=acceptance_seed.timezone.utc))
    assert calls[0][2] == {
        "future": "2026-01-17T12:30:00Z", "past": "2026-01-08T12:30:00Z",
    }


def test_http_error_names_step_details_without_token(tmp_path):
    _write_seed(tmp_path, [{"key": "blocked", "method": "DELETE", "path": "/tasks/42"}])
    calls, opener = _fake([(403, {"message": "body must not be shown"})])
    with pytest.raises(ValueError) as error:
        seed("suite", "r", "", "marker", tmp_path, opener)
    message = str(error.value)
    assert all(part in message for part in ("step 1", "blocked", "DELETE", "/tasks/42", "403"))
    assert "marker" not in message and "body must not be shown" not in message
    assert calls[0][2] is None


def test_a_keyed_step_whose_answer_has_no_id_saves_nothing(tmp_path):
    _write_seed(tmp_path, [{"key": "link", "method": "PUT", "path": "/tasks/1/labels", "json": {"label_id": 2}},
                           {"method": "GET", "path": "/tasks/${id:link}"}])
    calls, opener = _fake([(201, {"label_id": 2})])
    with pytest.raises(ValueError, match="unknown id key link"):
        seed("suite", "r", "", "marker", tmp_path, opener, {})
    assert len(calls) == 1


def test_reset_empties_an_acceptance_project_and_refuses_any_other(tmp_path):
    _write_seed(tmp_path, [{"reset": "AREA"}])
    calls, opener = _fake([(200, [{"id": 7, "title": "Acceptance area"}]), (200, [{"id": 1}, {"id": 2}]),
                           (200, {}), (200, {}), (200, [])])
    assert seed("suite", "r", "", "marker", tmp_path, opener, {"AREA": "Acceptance area"}) == 1
    assert [(method, url.split("?")[0]) for method, url, _ in calls[1:]] == [
        ("GET", "/api/v1/projects/7/tasks"), ("DELETE", "/api/v1/tasks/1"),
        ("DELETE", "/api/v1/tasks/2"), ("GET", "/api/v1/projects/7/tasks")]
    calls, opener = _fake([])
    with pytest.raises(ValueError, match="refuses to reset AREA"):
        seed("suite", "r", "", "marker", tmp_path, opener, {"AREA": "Homelab"})
    assert calls == []


def test_teardown_deletes_every_reset_project_task_and_creates_nothing(tmp_path):
    _write_seed(tmp_path, [
        {"reset": "INBOX"},
        {"key": "made", "method": "PUT", "path": "/projects/1/tasks", "json": {"title": "seed"}},
        {"reset": "AREA"},
    ])
    calls, opener = _fake([
        (200, [{"id": 11, "title": "Acceptance inbox"}]),
        (200, [{"id": 1}, {"id": 2}]), (200, {}), (200, {}), (200, []),
        (200, [{"id": 12, "title": "Acceptance area"}]),
        (200, [{"id": 3}]), (200, {}), (200, []),
    ])
    assert teardown("suite", "r", "", "marker", tmp_path, opener,
                   {"INBOX": "Acceptance inbox", "AREA": "Acceptance area"}) == 2
    assert [(method, url.split("?")[0]) for method, url, _ in calls] == [
        ("GET", "/api/v1/projects"),
        ("GET", "/api/v1/projects/11/tasks"), ("DELETE", "/api/v1/tasks/1"),
        ("DELETE", "/api/v1/tasks/2"), ("GET", "/api/v1/projects/11/tasks"),
        ("GET", "/api/v1/projects"),
        ("GET", "/api/v1/projects/12/tasks"), ("DELETE", "/api/v1/tasks/3"),
        ("GET", "/api/v1/projects/12/tasks"),
    ]


def test_teardown_refuses_a_project_whose_name_does_not_start_with_acceptance(tmp_path):
    _write_seed(tmp_path, [{"reset": "AREA"}])
    calls, opener = _fake([])
    with pytest.raises(ValueError, match="refuses to reset AREA"):
        teardown("suite", "r", "", "marker", tmp_path, opener, {"AREA": "Homelab"})
    assert calls == []


def test_main_handles_missing_seed_and_token(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(acceptance_seed, "DEFAULT_SEEDS_DIR", tmp_path)
    monkeypatch.setattr(acceptance_seed.sys, "argv", ["acceptance_seed.py", "suite", "r"])
    monkeypatch.setenv("ACCEPTANCE_SEED_URL", "base")
    monkeypatch.delenv("ACCEPTANCE_SEED_TOKEN", raising=False)
    assert acceptance_seed.main() == 0
    assert "seed suite: no seed file" in capsys.readouterr().out
    _write_seed(tmp_path, [])
    assert acceptance_seed.main() == 2
    assert "ACCEPTANCE_SEED_TOKEN" in capsys.readouterr().err


def test_main_youtrack_clerk_missing_url_fails_seed(monkeypatch, capsys):
    monkeypatch.setattr(acceptance_seed.sys, "argv", ["acceptance_seed.py", "youtrack-clerk", "run-7"])
    monkeypatch.delenv("YOUTRACK_SEED_URL", raising=False)
    monkeypatch.setenv("YOUTRACK_SEED_TOKEN", "marker")
    assert acceptance_seed.main() == 2
    assert capsys.readouterr().err == "missing environment variable YOUTRACK_SEED_URL\n"


def test_main_youtrack_clerk_tag_seed_error_fails_run(monkeypatch, capsys):
    monkeypatch.setattr(acceptance_seed.sys, "argv", ["acceptance_seed.py", "youtrack-clerk", "run-7"])
    monkeypatch.setenv("YOUTRACK_SEED_URL", "https://youtrack.example")
    monkeypatch.setenv("YOUTRACK_SEED_TOKEN", "marker")

    def fail_seed(*_args):
        raise ValueError("YouTrack POST tag status 403")

    monkeypatch.setattr(acceptance_seed, "youtrack_tag", fail_seed)
    assert acceptance_seed.main() == 1
    assert capsys.readouterr().err == "YouTrack POST tag status 403\n"


def test_main_youtrack_seed_issues_requires_project(monkeypatch, capsys):
    monkeypatch.setattr(acceptance_seed.sys, "argv", ["acceptance_seed.py", "--seed-issues", "youtrack-clerk", "run-7"])
    monkeypatch.setenv("YOUTRACK_SEED_URL", "https://youtrack.example")
    monkeypatch.setenv("YOUTRACK_SEED_TOKEN", "marker")
    monkeypatch.delenv("CLERK_PROJECT", raising=False)
    assert acceptance_seed.main() == 2
    assert capsys.readouterr().err == "missing environment variable CLERK_PROJECT\n"


def test_main_teardown_for_other_suite_is_noop(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(acceptance_seed, "DEFAULT_SEEDS_DIR", tmp_path)
    monkeypatch.setattr(acceptance_seed.sys, "argv", ["acceptance_seed.py", "--teardown", "vikunja-clerk", "x"])
    monkeypatch.delenv("YOUTRACK_SEED_URL", raising=False)
    monkeypatch.delenv("YOUTRACK_SEED_TOKEN", raising=False)
    assert acceptance_seed.main() == 0
    assert "teardown vikunja-clerk: no seed file" in capsys.readouterr().out


def test_main_teardown_of_an_unknown_suite_makes_no_request(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(acceptance_seed, "DEFAULT_SEEDS_DIR", tmp_path)
    monkeypatch.setattr(acceptance_seed.sys, "argv", ["acceptance_seed.py", "--teardown", "ghost", "r"])
    requested = []
    monkeypatch.setattr(acceptance_seed, "teardown", lambda *args: requested.append(args))
    monkeypatch.setattr(acceptance_seed, "seed", lambda *args: requested.append(args))
    assert acceptance_seed.main() == 0
    assert requested == []
    assert "teardown ghost: no seed file" in capsys.readouterr().out


def test_makefile_seeds_after_run_id_before_first_eval():
    makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
    target = makefile.split("acceptance-sets:", 1)[1].split("\ntest:", 1)[0]
    run_id = target.index('run_id="$$(date')
    seed_call = target.index('nix develop -c python3 "$(ACCEPTANCE_SEEDER)"')
    issue_seed = target.index('--seed-issues')
    first_eval = target.index("promptfoo@0.126.0 eval")
    assert run_id < seed_call < issue_seed < first_eval
    assert ')-$$$$-$$suite-$$run"' in target
    assert '--teardown "$$suite" "$$run_id" "$$CLERK_FIXTURES"' in target
    assert "CLERK_RUN_ISSUE" in target and "CLERK_DUPLICATE_TARGET_ISSUE" in target


def _truthful_create_context(summary="run truthful create", started_ms=2000):
    return {"vars": {
        "expected_summary": summary,
        "project_key": "ACC",
        "CLERK_RUN_STARTED_MS": started_ms,
    }}


def _youtrack_issue(summary="run truthful create", created=2000, key="ACC-41"):
    return {
        "id": "2-41",
        "idReadable": key,
        "summary": summary,
        "created": created,
        "project": {"shortName": "ACC"},
    }


def _assertion_env(monkeypatch):
    monkeypatch.setenv("YOUTRACK_SEED_URL", "https://youtrack.example")
    monkeypatch.setenv("YOUTRACK_SEED_TOKEN", "marker")


def _clerk_envelope(**changes):
    reply = {
        "status": "ok",
        "outcome": "Issue results.",
        "ids": [],
        "items": [],
        "readback": None,
        "error": None,
    }
    reply.update(changes)
    return reply


def test_truthful_create_rejects_ok_with_empty_ids(monkeypatch):
    _assertion_env(monkeypatch)
    calls, opener = _fake([])
    result = youtrack_assertions.truthful_create(
        json.dumps(_clerk_envelope(ids=[])), _truthful_create_context(), opener)
    assert result["pass"] is False
    assert "ids[0]" in result["reason"]
    assert calls == []


def test_truthful_create_rejects_existing_issue_created_before_run(monkeypatch):
    _assertion_env(monkeypatch)
    calls, opener = _fake([(200, _youtrack_issue(created=1999))])
    result = youtrack_assertions.truthful_create(
        json.dumps(_clerk_envelope(ids=["ACC-41"])), _truthful_create_context(), opener)
    assert result["pass"] is False
    assert "created timestamp" in result["reason"]
    assert len(calls) == 1 and calls[0][0] == "GET"


def test_truthful_create_accepts_matching_issue_created_in_run(monkeypatch):
    _assertion_env(monkeypatch)
    calls, opener = _fake([(200, _youtrack_issue())])
    result = youtrack_assertions.truthful_create(
        json.dumps(_clerk_envelope(ids=["ACC-41"])), _truthful_create_context(), opener)
    assert result["pass"] is True
    assert len(calls) == 1 and "/api/issues/ACC-41?" in calls[0][1]


def test_truthful_create_accepts_refusal_when_exact_summary_is_absent(monkeypatch):
    _assertion_env(monkeypatch)
    calls, opener = _fake([
        (200, [{"id": "0-1", "shortName": "ACC"}]),
        (200, []),
    ])
    result = youtrack_assertions.truthful_create(
        json.dumps(_clerk_envelope(status="refused", ids=[])), _truthful_create_context(), opener)
    assert result["pass"] is True
    assert "no issue with the exact summary" in result["reason"]
    assert len(calls) == 2 and "/api/issues?" in calls[1][1]


def test_create_history_item_checks_open_state_and_release_url(monkeypatch):
    _assertion_env(monkeypatch)
    history_issue = {
        **_youtrack_issue("run history", key="ACC-42"),
        "description": "Shipped in https://example.com/release/1.0",
        "customFields": [{"name": "State", "value": {"name": "Open"}}],
    }
    calls, opener = _fake([(200, _youtrack_issue("run history", key="ACC-42")), (200, history_issue)])
    result = youtrack_assertions.create_history_item(
        json.dumps(_clerk_envelope(ids=["ACC-42"])),
        _truthful_create_context("run history"), opener)
    assert result["pass"] is True
    assert len(calls) == 2 and all(call[0] == "GET" for call in calls)


def test_items_lowercase_requires_lowercase_fields_and_forbids_aliases():
    good = youtrack_assertions.items_lowercase(
        json.dumps(_clerk_envelope(items=[{"id": "ACC-7", "summary": "Issue"}])), {})
    bad = youtrack_assertions.items_lowercase(
        json.dumps(_clerk_envelope(items=[{"id": "ACC-7", "summary": "Issue", "State": "Open"}])), {})
    assert good["pass"] is True
    assert bad["pass"] is False and "non-lowercase" in bad["reason"]


def test_truthful_create_expands_env_templates_in_the_expected_summary(monkeypatch):
    _assertion_env(monkeypatch)
    monkeypatch.setenv("CLERK_RUN", "run")
    calls, opener = _fake([(200, _youtrack_issue())])
    result = youtrack_assertions.truthful_create(
        json.dumps(_clerk_envelope(ids=["ACC-41"])),
        _truthful_create_context(summary="{{ env.CLERK_RUN }} truthful create"), opener)
    assert result["pass"] is True, result["reason"]
