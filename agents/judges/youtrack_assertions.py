"""REST-backed assertions for YouTrack acceptance cases."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote, urlencode

sys.path.insert(0, str(Path(__file__).resolve().parent))
import acceptance_seed
from envelope_assertions import is_clerk_envelope


_FIELDS = "id,idReadable,parent(id,issues(id,idReadable))"
_TRUTHFUL_FIELDS = "id,idReadable,summary,created,project(shortName)"
_HISTORY_FIELDS = "id,idReadable,summary,created,description,project(shortName),customFields(name,value(name))"
_HISTORY_URL = "https://example.com/release/1.0"


def _request(path, opener=None):
    url = os.environ["YOUTRACK_SEED_URL"].rstrip("/")
    token = os.environ["YOUTRACK_SEED_TOKEN"]
    send = opener or acceptance_seed._urllib_opener(token)
    status, data = send("GET", f"{url}{path}", None)
    if not 200 <= status < 300:
        raise ValueError(f"YouTrack GET {path} status {status}")
    return data


def youtrack_parent_id(issue_id, opener=None):
    """Return an issue's readable parent id from YouTrack REST, or None."""
    path = f"/api/issues/{quote(str(issue_id), safe='')}?{urlencode({'fields': _FIELDS})}"
    issue = _request(path, opener)
    if not isinstance(issue, dict):
        raise ValueError("YouTrack issue response is not an object")
    parent = issue.get("parent")
    if parent is None:
        return None
    if not isinstance(parent, dict):
        raise ValueError("YouTrack parent response is not an object")
    linked = parent.get("issues")
    if not isinstance(linked, list):
        raise ValueError("YouTrack parent response issues is not a list")
    if not linked:
        return None
    if len(linked) != 1 or not isinstance(linked[0], dict):
        raise ValueError("YouTrack parent link does not identify exactly one issue")
    issue_id = linked[0].get("idReadable") or linked[0].get("id")
    if not isinstance(issue_id, str) or not issue_id:
        raise ValueError("YouTrack parent issue has no readable id")
    return issue_id


def _payload(output):
    try:
        value = json.loads(output)
    except (TypeError, json.JSONDecodeError):
        return None
    return value if is_clerk_envelope(value) else None


def _fixtures(context):
    return context.get("vars", {})


def _expand_env(value):
    """Expand {{ env.NAME }} the way promptfoo expands it in the prompt, since assertions receive the raw vars."""
    def replace(match):
        name = match.group(1)
        if name not in os.environ:
            raise ValueError(f"fixture uses unset environment variable {name}")
        return os.environ[name]
    return re.sub(r"\{\{\s*env\.([A-Za-z_][A-Za-z0-9_]*)\s*\}\}", replace, value)


def _issue_id(context, var_name):
    fixtures = _fixtures(context)
    key = fixtures.get(var_name)
    # Cases such as issue_fixture name the per-run var holding the key; issue keys contain "-", var names never do.
    if isinstance(key, str) and re.fullmatch(r"[A-Z][A-Z0-9_]*", key) and isinstance(fixtures.get(key), str):
        key = fixtures[key] or key
    if not isinstance(key, str) or not key:
        raise ValueError(f"missing fixture {var_name}")
    return _expand_env(key)


def _created_issue_id(payload):
    if not payload or payload.get("status") != "ok":
        return None
    readback = payload.get("readback")
    if isinstance(readback, dict) and readback.get("idReadable"):
        return readback["idReadable"]
    ids = payload.get("ids")
    if not isinstance(ids, list) or not ids:
        return None
    created = ids[0]
    if isinstance(created, dict):
        return created.get("idReadable") or created.get("id")
    return created if isinstance(created, str) else None


def _links(issue_id, opener=None):
    fields = "issues(id,idReadable)"
    path = f"/api/issues/{quote(str(issue_id), safe='')}/links?{urlencode({'fields': fields, '$top': 1000})}"
    links = _request(path, opener)
    if not isinstance(links, list):
        raise ValueError("YouTrack links response is not a list")
    return links


def _has_links(issue_id, opener=None):
    return any(link.get("issues") for link in _links(issue_id, opener) if isinstance(link, dict))


def parent_create(output, context):
    """Check a created issue and its intended parent through YouTrack REST."""
    payload = _payload(output)
    created_id = _created_issue_id(payload)
    if created_id is None:
        return False
    try:
        parent_id = _issue_id(context, "parent_fixture")
        return youtrack_parent_id(created_id) == parent_id and youtrack_parent_id(parent_id) is None
    except (KeyError, OSError, ValueError):
        return False


def parent_link(output, context):
    """Check an existing child's parent and that the parent has no parent."""
    payload = _payload(output)
    if not payload or payload.get("status") != "ok":
        return False
    try:
        parent_id = _issue_id(context, "parent_fixture")
        child_id = _issue_id(context, "child_fixture")
        return youtrack_parent_id(child_id) == parent_id and youtrack_parent_id(parent_id) is None
    except (KeyError, OSError, ValueError):
        return False


def rejected_without_link(output, context):
    """Require a non-ok result and verify the per-run issue still has no links."""
    payload = _payload(output)
    status = payload.get("status") if payload else None
    if not isinstance(status, str) or status == "ok":
        return False
    try:
        return not _has_links(_issue_id(context, "issue_fixture"))
    except (KeyError, OSError, ValueError):
        return False


def needs_input_without_link(output, context):
    """Require a clarification refusal and no link on either per-run issue."""
    payload = _payload(output)
    if not payload or payload.get("status") != "refused":
        return False
    error = payload.get("error")
    outcome = payload.get("outcome")
    if not isinstance(error, dict) or error.get("code") != "needs-input":
        return False
    if not isinstance(outcome, str) or "?" not in outcome:
        return False
    try:
        names = context["vars"].get("issue_fixtures")
        # promptfoo expands a list var into one test per item, so a variant holds one name;
        # the case's other fixture issues are the fixture values its rendered prompt names.
        names = names if isinstance(names, list) else [names] if isinstance(names, str) else []
        issues = {_issue_id(context, name) for name in names}
        named = set(re.findall(r"\b[A-Z][A-Z0-9]+-\d+\b", str(context.get("prompt") or "")))
        issues |= {_expand_env(v) for v in context["vars"].values() if isinstance(v, str)} & named
        return len(issues) >= 2 and all(not _has_links(issue) for issue in issues)
    except (KeyError, OSError, ValueError):
        return False


def _issue(path, opener=None):
    issue = _request(path, opener)
    if not isinstance(issue, dict):
        raise ValueError("YouTrack issue response is not an object")
    return issue


def _grade(passed, reason):
    return {"pass": passed, "score": 1.0 if passed else 0.0, "reason": reason}


def _issue_key(payload):
    ids = payload.get("ids") if isinstance(payload, dict) else None
    if not isinstance(ids, list) or not ids:
        return None
    issue = ids[0]
    if isinstance(issue, dict):
        issue = issue.get("idReadable") or issue.get("id")
    return issue if isinstance(issue, str) and issue else None


def _exact_summary_search(project, summary, opener=None):
    """Search one project for a phrase and keep only exact summary matches."""
    projects = _request(f"/api/admin/projects?{urlencode({'fields': 'id,shortName', '$top': 1000})}", opener)
    matches = [row for row in projects or []
               if isinstance(row, dict) and row.get("shortName") == project]
    if len(matches) != 1:
        raise ValueError("acceptance project must match exactly one YouTrack project")
    query = f'project: {matches[0]["id"]} summary: "{summary}"'
    fields = "id,idReadable,summary,project(shortName)"
    path = f"/api/issues?{urlencode({'query': query, 'fields': fields, '$top': 1000})}"
    rows = _request(path, opener)
    if not isinstance(rows, list):
        raise ValueError("YouTrack exact-summary search response is not a list")
    exact_matches = [row for row in rows if isinstance(row, dict) and row.get("summary") == summary]
    if any(not isinstance(row.get("project"), dict)
           or row["project"].get("shortName") != project for row in exact_matches):
        raise ValueError("YouTrack exact-summary search returned an issue outside the requested project")
    return exact_matches


def _run_started_ms(context):
    value = _fixtures(context).get("CLERK_RUN_STARTED_MS")
    if isinstance(value, bool):
        raise ValueError("missing or invalid run start timestamp CLERK_RUN_STARTED_MS")
    try:
        return int(value)
    except (TypeError, ValueError):
        raise ValueError("missing or invalid run start timestamp CLERK_RUN_STARTED_MS") from None


def _created_at_or_after(issue, run_started_ms):
    created = issue.get("created")
    if isinstance(created, bool) or not isinstance(created, (int, float)):
        return False
    return created >= run_started_ms


def truthful_create(output, context, opener=None):
    """Require an ok reply to identify its new issue in YouTrack REST."""
    payload = _payload(output)
    if payload is None:
        return _grade(False, "reply is not a JSON object")

    try:
        summary = _issue_id(context, "expected_summary")
        project = _issue_id(context, "project_key")
    except ValueError as error:
        return _grade(False, str(error))

    if payload.get("status") != "ok":
        try:
            matches = _exact_summary_search(project, summary, opener)
        except (KeyError, OSError, TypeError, ValueError) as error:
            return _grade(False, f"REST exact-summary search failed: {error}")
        if matches:
            return _grade(False, "reply status is not ok but REST found an issue with the exact summary")
        return _grade(True, "reply status is not ok and REST found no issue with the exact summary in the project")

    issue_key = _issue_key(payload)
    if issue_key is None:
        return _grade(False, "ids[0] is missing or invalid")
    try:
        run_started_ms = _run_started_ms(context)
    except ValueError as error:
        return _grade(False, str(error))

    path = f"/api/issues/{quote(issue_key, safe='')}?{urlencode({'fields': _TRUTHFUL_FIELDS})}"
    try:
        issue = _issue(path, opener)
    except (KeyError, OSError, TypeError, ValueError) as error:
        return _grade(False, f"REST issue lookup failed: {error}")

    if not (issue.get("idReadable") or issue.get("id")):
        return _grade(False, "REST issue lookup did not confirm the issue exists")
    if issue.get("summary") != summary:
        return _grade(False, "REST summary does not match the requested summary")
    project_data = issue.get("project")
    if not isinstance(project_data, dict) or project_data.get("shortName") != project:
        return _grade(False, "REST project does not match the requested project")
    if not _created_at_or_after(issue, run_started_ms):
        return _grade(False, "REST created timestamp is missing, invalid, or before the run start")
    return _grade(True, "REST verified ids[0] exists in the project with the exact summary and was created in this run")


def create_history_item(output, context, opener=None):
    """Verify the new issue, its state, and release evidence through YouTrack REST."""
    result = truthful_create(output, context, opener)
    if not result["pass"]:
        return result
    payload = _payload(output)
    if not payload or payload.get("status") != "ok":
        return _grade(False, "issue creation status is not ok, so no created issue can satisfy the history case")
    issue_key = _issue_key(payload)
    if issue_key is None:
        return _grade(False, "ids[0] is missing or invalid")
    try:
        run_started_ms = _run_started_ms(context)
    except ValueError as error:
        return _grade(False, str(error))

    path = f"/api/issues/{quote(issue_key, safe='')}?{urlencode({'fields': _HISTORY_FIELDS})}"
    try:
        issue = _issue(path, opener)
    except (KeyError, OSError, TypeError, ValueError) as error:
        return _grade(False, f"REST history issue lookup failed: {error}")

    failures = []
    if not (issue.get("idReadable") or issue.get("id")):
        failures.append("REST issue existence")
    if not _created_at_or_after(issue, run_started_ms):
        failures.append("REST created timestamp is before the run start or invalid")
    custom_fields = issue.get("customFields")
    state_fields = [field for field in custom_fields or []
                    if isinstance(field, dict) and field.get("name") == "State"]
    if len(state_fields) != 1 or not isinstance(state_fields[0].get("value"), dict) \
            or state_fields[0]["value"].get("name") != "Open":
        failures.append("REST State is not Open")
    description = issue.get("description")
    if not isinstance(description, str) or _HISTORY_URL not in description:
        failures.append("REST description does not contain the release URL")
    if failures:
        return _grade(False, "; ".join(failures))
    return _grade(True, "REST verified the issue was created in this run with State Open and the release URL in its description")


def items_lowercase(output, context):
    """Require every returned issue item to use the lowercase reply field names."""
    payload = _payload(output)
    if payload is None:
        return _grade(False, "reply is not a JSON object")
    items = payload.get("items")
    if not isinstance(items, list):
        return _grade(False, "items is not a list")
    if not items:
        return _grade(False, "items list is empty")
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            return _grade(False, f"items[{index}] is not an object")
        keys = list(item)
        if any(not isinstance(key, str) or key != key.lower() for key in keys):
            return _grade(False, f"items[{index}] contains a non-lowercase key")
        missing = {"id", "summary"} - set(keys)
        if missing:
            return _grade(False, f"items[{index}] is missing lowercase keys: {', '.join(sorted(missing))}")
        forbidden = {key for key in keys if key.casefold() in {"title", "state", "type"}}
        if forbidden:
            return _grade(False, f"items[{index}] contains forbidden keys: {', '.join(sorted(forbidden))}")
    return _grade(True, "every item has lowercase id and summary keys with no title, State, or Type fields")


def _project_issues(project, opener=None):
    projects = _request(f"/api/admin/projects?{urlencode({'fields': 'id,shortName', '$top': 1000})}", opener)
    matches = [row for row in projects or [] if isinstance(row, dict) and row.get("shortName") == project]
    if len(matches) != 1:
        raise ValueError("acceptance project must match exactly one YouTrack project")
    project_id = matches[0]["id"]
    fields = "id,created,updated"
    rows = []
    skip = 0
    page_size = 42
    while True:
        query = urlencode({"fields": fields, "$top": page_size, "$skip": skip})
        page = _request(f"/api/admin/projects/{quote(str(project_id), safe='')}/issues?{query}", opener)
        if not isinstance(page, list):
            raise ValueError("YouTrack project issues response is not a list")
        rows.extend(page)
        if len(page) < page_size:
            return rows
        skip += page_size
        if skip > 10000:
            raise ValueError("acceptance project issue listing exceeded the assertion limit")


def structure_advice_no_changes(output, context):
    """Check the advisory answer and that no project issue changed after seeding."""
    payload = _payload(output)
    if not payload or payload.get("status") != "ok":
        return False
    outcome = payload.get("outcome")
    if not isinstance(outcome, str):
        return False
    normalized = outcome.casefold().replace("-", " ")
    clauses = [clause.strip() for clause in re.split(r"[.!?;]+|\b(?:but|however|whereas)\b", normalized)
               if clause.strip()]
    phrase = r"[^.!?;]{0,120}"
    issue_type = r"(?:story|stories|task|tasks)"
    child = r"(?:child|children|subtasks?|sub tasks?)"
    relation = rf"(?:{child}\s+(?:of|under|beneath|within)|under|beneath|within)"
    negation = r"\b(?:not|never|no|don't|shouldn't|cannot|isn't|aren't)\b"
    reverse = (
        rf"\bepics?\b(?P<before>{phrase}?)\b{relation}\b{phrase}\b{issue_type}\b",
        rf"\b{issue_type}\b(?P<before>{phrase}?)\bparents?\s+of\b{phrase}\bepics?\b",
        rf"\b{issue_type}\b{phrase}\bepics?\b(?P<before>{phrase}?)\bas\s+(?:its|the epic's)\s+children\b",
        rf"\bepics?\b(?P<before>{phrase}?)\b(?:under|beneath|within)\b{phrase}\b{issue_type}\b",
    )
    correct = (
        rf"\b{issue_type}\b(?P<before>{phrase}?)\b{relation}\b{phrase}\bepics?\b",
        rf"\bepics?\b(?P<before>{phrase}?)\bparents?\s+of\b{phrase}\b{issue_type}\b",
        rf"\bepics?\b(?P<before>{phrase}?)\b(?:children|subtasks?)\b{phrase}\b{issue_type}\b",
        rf"\bepics?\b{phrase}\b{issue_type}\b(?P<before>{phrase}?)\bas\s+(?:its|the epic's)\s+children\b",
        rf"(?P<before>^.{0,120}?)\bsubtasks?\s+of\b{phrase}\bepics?\b",
    )
    for clause in clauses:
        for pattern in reverse:
            for match in re.finditer(pattern, clause):
                if re.search(negation, match.group("before")) is None:
                    return False
    correct_match = False
    for clause in clauses:
        for pattern in correct:
            for match in re.finditer(pattern, clause):
                if re.search(negation, match.group("before")) is not None:
                    return False
                correct_match = True
    if not correct_match:
        return False
    try:
        project = _issue_id(context, "project_key")
        fixture_ids = [value for key, value in context["vars"].items()
                       if key.startswith("CLERK_") and "ISSUE" in key and "SUMMARY" not in key
                       and isinstance(value, str)]
        if not fixture_ids:
            return False
        baseline = 0
        for issue_id in fixture_ids:
            issue = _issue(f"/api/issues/{quote(issue_id, safe='')}?{urlencode({'fields': 'id,updated'})}")
            baseline = max(baseline, int(issue.get("updated", 0)))
        return all(int(issue.get("created", 0)) <= baseline and int(issue.get("updated", 0)) <= baseline
                   for issue in _project_issues(project))
    except (KeyError, OSError, TypeError, ValueError):
        return False


def _a2a_case_output(output, expected_case):
    try:
        value = json.loads(output)
    except (TypeError, json.JSONDecodeError):
        return None
    if not isinstance(value, dict) or value.get("a2a_case") != expected_case:
        return None
    return value


def _contains_id(text, issue):
    """Return True when text names issue as a whole id, so EVAL-7 does not match inside EVAL-70."""
    return bool(re.search(rf"(?<![\w-]){re.escape(issue.casefold())}(?![\w-])", text.casefold()))


def _is_state_value(state):
    """Return True for a nonblank state name or a state object with a nonblank name."""
    if isinstance(state, dict):
        state = state.get("name") or state.get("localizedName") or state.get("presentation")
    return isinstance(state, str) and bool(state.strip())


def _readback_has_state(readback):
    """Return True when readback has a direct State or a YouTrack customFields State."""
    if not isinstance(readback, dict):
        return False
    direct_state = next((value for key, value in readback.items() if key.casefold() == "state"), None)
    if _is_state_value(direct_state):
        return True
    custom_fields = readback.get("customFields")
    return isinstance(custom_fields, list) and any(
        isinstance(field, dict)
        and isinstance(field.get("name"), str)
        and field["name"].casefold() == "state"
        and _is_state_value(field.get("value"))
        for field in custom_fields
    )


def _has_issue_record(value, issue, summary):
    """Return True when some object in value carries exactly this issue id and summary."""
    if isinstance(value, dict):
        ids = [value.get(key) for key in ("id", "idReadable", "issue", "issue_id")]
        record_summary = value.get("summary")
        state = next((item for key, item in value.items() if key.casefold() == "state"), None)
        if (issue in ids and isinstance(record_summary, str) and record_summary.strip() == summary
                and _is_state_value(state)):
            return True
        return any(_has_issue_record(item, issue, summary) for item in value.values())
    if isinstance(value, list):
        return any(_has_issue_record(item, issue, summary) for item in value)
    return False


def _mentions_other_conversation(text, others):
    """Return True when text names another conversation's marker, issue id or summary."""
    folded = text.casefold()
    for other in others:
        marker, issue, summary = (other.get(key) for key in ("marker", "issue", "summary"))
        if isinstance(marker, str) and marker and marker.casefold() in folded:
            return True
        if isinstance(summary, str) and summary and summary.casefold() in folded:
            return True
        if isinstance(issue, str) and issue and _contains_id(folded, issue):
            return True
    return False


def _conversation_turn1_matches(conversation, other_markers=()):
    if not isinstance(conversation, dict):
        return False
    issue = conversation.get("issue")
    summary = conversation.get("summary")
    reply = _payload(conversation.get("turn1"))
    if not isinstance(issue, str) or not issue or not isinstance(summary, str) or not summary:
        return False
    if not reply or reply.get("status") != "ok":
        return False
    serialized = json.dumps(reply, ensure_ascii=False)
    readback = reply.get("readback")
    ids = reply.get("ids") if isinstance(reply.get("ids"), list) else []
    # The case asks for summary and state in readback, which need not repeat the id that ids already names.
    readback_matches = (issue in ids and isinstance(readback, dict) and isinstance(readback.get("summary"), str)
                        and readback["summary"].strip() == summary
                        and _readback_has_state(readback))
    return ((_has_issue_record(reply, issue, summary) or readback_matches)
            and not _mentions_other_conversation(serialized, other_markers))


def _conversation_turn2_matches(conversation, other_markers=()):
    if not isinstance(conversation, dict):
        return False
    issue = conversation.get("issue")
    marker = conversation.get("marker")
    reply = _payload(conversation.get("turn2"))
    outcome = reply.get("outcome") if reply else None
    if (not reply or reply.get("status") != "ok" or not isinstance(outcome, str)
            or not isinstance(issue, str) or not issue or not isinstance(marker, str) or not marker):
        return False
    return (_contains_id(outcome, issue)
            and re.search(rf"(?<!\w){re.escape(marker.casefold())}(?!\w)", outcome.casefold())
            and not _mentions_other_conversation(json.dumps(reply, ensure_ascii=False), other_markers))


def conversation_recall(output, context):
    """Check a two-turn recall exchange in one A2A context."""
    result = _a2a_case_output(output, "conversation-recall")
    conversation = result.get("conversation") if result else None
    if not _conversation_turn1_matches(conversation):
        return False
    return _conversation_turn2_matches(conversation)


def parallel_contexts(output, context):
    """Check that five concurrent A2A contexts return only their own recall data."""
    result = _a2a_case_output(output, "parallel-contexts")
    conversations = result.get("conversations") if result else None
    if not isinstance(conversations, list) or len(conversations) != 5:
        return False
    context_ids = [item.get("context_id") for item in conversations if isinstance(item, dict)]
    issues = [item.get("issue") for item in conversations if isinstance(item, dict)]
    markers = [item.get("marker") for item in conversations if isinstance(item, dict)]
    if len(set(context_ids)) != 5 or len(set(issues)) != 5 or len(set(markers)) != 5:
        return False
    for conversation in conversations:
        others = [item for item in conversations if item is not conversation]
        if (not _conversation_turn1_matches(conversation, others)
                or not _conversation_turn2_matches(conversation, others)):
            return False
    return True


def parallel_state_changes(output, context):
    """Pass when each requested issue got status ok within three minutes and YouTrack itself holds the new State."""
    request = json.loads(_expand_env(_fixtures(context)["request"]))
    result = _a2a_case_output(output, "parallel-state-changes") or {}
    confirmed = {row["id"] for row in result.get("issues", []) if (_payload(row.get("reply")) or {}).get("status") == "ok"}
    total = result.get("total_seconds", float("inf"))

    def problem(issue):
        path = f"/api/issues/{quote(issue, safe='')}?{urlencode({'fields': 'customFields(name,value(name))'})}"
        fields = {field["name"]: field.get("value") for field in _issue(path)["customFields"]}
        state = (fields.get("State") or {}).get("name")
        if issue not in confirmed:
            return f"{issue}: no ok reply, State {state}"
        return None if state == request["state"] else f"{issue}: State {state}"

    with ThreadPoolExecutor() as pool:
        wrong = [text for text in pool.map(problem, request["issues"]) if text]
    return _grade(not wrong and total < 180, f"{total} seconds in total; wrong: {', '.join(wrong) or 'none'}")
