"""REST-backed assertions for YouTrack acceptance cases."""
import json
import os
import sys
from pathlib import Path
from urllib.parse import quote, urlencode

sys.path.insert(0, str(Path(__file__).resolve().parent))
import acceptance_seed


_FIELDS = "id,idReadable,parent(id,issues(id,idReadable))"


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
    if not isinstance(linked, list) or len(linked) != 1 or not isinstance(linked[0], dict):
        raise ValueError("YouTrack parent link does not identify exactly one issue")
    return linked[0].get("idReadable") or linked[0].get("id")


def _payload(output):
    try:
        value = json.loads(output)
    except (TypeError, json.JSONDecodeError):
        return None
    return value if isinstance(value, dict) else None


def _fixtures(context):
    return context.get("vars", {})


def _issue_id(context, var_name):
    key = _fixtures(context).get(var_name)
    if not isinstance(key, str) or not key:
        raise ValueError(f"missing fixture {var_name}")
    return key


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
        return isinstance(names, list) and len(names) == 2 and all(
            not _has_links(_issue_id(context, name)) for name in names
        )
    except (KeyError, OSError, ValueError):
        return False


def _issue(path, opener=None):
    issue = _request(path, opener)
    if not isinstance(issue, dict):
        raise ValueError("YouTrack issue response is not an object")
    return issue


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
    normalized = outcome.lower().replace("-", " ") if isinstance(outcome, str) else ""
    if "epic" not in normalized or not ("subtask" in normalized or "sub task" in normalized):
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
