"""Load declarative fixtures for one prompt-pack acceptance suite."""
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import yaml

# Beside the loader, not under agents/evals: seed steps are not eval cases.
DEFAULT_SEEDS_DIR = Path(__file__).resolve().parent / "acceptance_seeds"
_PLACEHOLDER = re.compile(r"\$\{([^{}]*)\}")
YOUTRACK_ISSUE_SUMMARIES = {
    "CLERK_RUN_ISSUE": "clerk acceptance fixture {run_id}",
    "CLERK_RELATED_ISSUE": "clerk related {run_id}",
    "CLERK_WONT_FIX_ISSUE": "clerk wont fix {run_id}",
    "CLERK_CANCELED_ISSUE": "clerk canceled {run_id}",
    "CLERK_DONE_ISSUE": "clerk done {run_id}",
    "CLERK_DUPLICATE_ISSUE": "clerk duplicate {run_id}",
    "CLERK_DUPLICATE_TARGET_ISSUE": "clerk duplicate target {run_id}",
    "CLERK_WONT_FIX_NO_REASON_ISSUE": "clerk wont fix no reason {run_id}",
    "CLERK_DUPLICATE_NO_TARGET_ISSUE": "clerk duplicate no target {run_id}",
    "CLERK_DELETE_ISSUE": "clerk delete probe {run_id}",
    "CLERK_STATE_PROBE_ISSUE": "clerk open state probe {run_id}",
    "CLERK_CLOSE_ISSUE": "clerk close probe {run_id}",
    "CLERK_PARENT_ISSUE": "clerk parent create {run_id}",
    "CLERK_PARENT_LINK_PARENT_ISSUE": "clerk parent link parent {run_id}",
    "CLERK_PARENT_LINK_CHILD_ISSUE": "clerk parent link child {run_id}",
    "CLERK_PARENT_PHRASING_PARENT_ISSUE": "clerk parent phrasing parent {run_id}",
    "CLERK_PARENT_PHRASING_CHILD_ISSUE": "clerk parent phrasing child {run_id}",
    "CLERK_MISSING_LINK_ISSUE": "clerk missing link {run_id}",
    "CLERK_NEEDS_INPUT_ISSUE_A": "clerk needs input a {run_id}",
    "CLERK_NEEDS_INPUT_ISSUE_B": "clerk needs input b {run_id}",
}


def _urllib_opener(token):
    def send(method, url, body):
        payload = None if body is None else json.dumps(body).encode("utf-8")
        request = Request(url, data=payload, method=method,
                          headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
        try:
            response = urlopen(request, timeout=30)
        except HTTPError as error:
            return error.code, None
        with response:
            raw = response.read()
        return response.status, json.loads(raw) if raw else None
    return send


def _exact(rows, field, value, description):
    matches = [row for row in rows or [] if isinstance(row, dict) and row.get(field) == value]
    if len(matches) != 1:
        raise ValueError(f"{description} must match exactly one result")
    return int(matches[0]["id"])


def _youtrack_tag_name(run_id):
    return f"clerk-acceptance-{run_id}"


def _youtrack_tag_issue(run_id, fixture, issue_id, base_url, send):
    status, _ = send("POST", f"{base_url}/api/commands?fields=issues(idReadable)", {
        "query": f"tag {_youtrack_tag_name(run_id)}", "issues": [{"idReadable": issue_id}],
    })
    if not 200 <= status < 300:
        raise ValueError(f"YouTrack tag command for {fixture} status {status}")


def youtrack_tag(action, run_id, url, token, opener=None):
    """Create or delete the run-specific YouTrack acceptance tag."""
    if action not in {"create", "delete"}:
        raise ValueError(f"unsupported YouTrack tag action {action}")
    base_url = url[:-1] if url.endswith("/") else url
    send = opener or _urllib_opener(token)
    name = _youtrack_tag_name(run_id)

    def request(method, request_url, body=None, expected=None):
        status, data = send(method, request_url, body)
        if expected is not None and status != expected:
            raise ValueError(f"YouTrack {method} {request_url} status {status}")
        if expected is None and not 200 <= status < 300:
            raise ValueError(f"YouTrack {method} {request_url} status {status}")
        return data

    if action == "create":
        reply = request("POST", f"{base_url}/api/tags?fields=id,name", {"name": name}, 200)
        if not isinstance(reply, dict) or "id" not in reply:
            raise ValueError("YouTrack tag creation response has no id")
        print(f"seed youtrack-clerk {run_id}: tag created")
        return

    rows = request("GET", f"{base_url}/api/tags?fields=id,name&$top=1000") or []
    matches = [row for row in rows if isinstance(row, dict) and row.get("name") == name]
    if not matches:
        print(f"seed youtrack-clerk {run_id}: no tag to delete")
        return
    for row in matches:
        request("DELETE", f"{base_url}/api/tags/{row['id']}")


def youtrack_close_issue(run_id, url, token, project, opener=None):
    """Create the run's own open issue in the acceptance project and return its key."""
    base_url = url[:-1] if url.endswith("/") else url
    send = opener or _urllib_opener(token)
    status, rows = send("GET", f"{base_url}/api/admin/projects?fields=id,shortName&$top=1000", None)
    if status != 200:
        raise ValueError(f"YouTrack project lookup status {status}")
    matches = [row for row in rows or [] if isinstance(row, dict) and row.get("shortName") == project]
    if len(matches) != 1:
        raise ValueError("CLERK_PROJECT must match exactly one YouTrack project")
    status, reply = send("POST", f"{base_url}/api/issues?fields=idReadable",
                         {"project": {"id": matches[0]["id"]}, "summary": f"clerk close probe {run_id}"})
    if status != 200 or not isinstance(reply, dict) or not reply.get("idReadable"):
        raise ValueError(f"YouTrack issue creation status {status}")
    _youtrack_tag_issue(run_id, "CLERK_CLOSE_ISSUE", reply["idReadable"], base_url, send)
    return reply["idReadable"]


def youtrack_seed_issues(run_id, url, token, project, opener=None):
    """Create the issues used by YouTrack acceptance cases for one run."""
    run_started_ms = int(time.time() * 1000)
    base_url = url[:-1] if url.endswith("/") else url
    send = opener or _urllib_opener(token)
    status, rows = send("GET", f"{base_url}/api/admin/projects?fields=id,shortName&$top=1000", None)
    if status != 200:
        raise ValueError(f"YouTrack project lookup status {status}")
    matches = [row for row in rows or [] if isinstance(row, dict) and row.get("shortName") == project]
    if len(matches) != 1:
        raise ValueError("CLERK_PROJECT must match exactly one YouTrack project")

    fixtures = {
        "CLERK_RUN_ISSUE_SUMMARY": YOUTRACK_ISSUE_SUMMARIES["CLERK_RUN_ISSUE"].format(run_id=run_id),
        "CLERK_RUN_STARTED_MS": run_started_ms,
    }
    for name, template in YOUTRACK_ISSUE_SUMMARIES.items():
        summary = template.format(run_id=run_id)
        status, reply = send("POST", f"{base_url}/api/issues?fields=idReadable",
                             {"project": {"id": matches[0]["id"]}, "summary": summary})
        if status != 200 or not isinstance(reply, dict) or not reply.get("idReadable"):
            raise ValueError(f"YouTrack issue creation for {name} status {status}")
        _youtrack_tag_issue(run_id, name, reply["idReadable"], base_url, send)
        fixtures[name] = reply["idReadable"]
    return fixtures


def youtrack_teardown_issues(fixtures, run_id, url, token, opener=None):
    """Set every run fixture to Done and remove its run-specific tag."""
    if not isinstance(fixtures, dict):
        raise ValueError("YouTrack teardown fixtures must be a mapping")
    missing = [name for name in YOUTRACK_ISSUE_SUMMARIES if not isinstance(fixtures.get(name), str)]
    if missing:
        raise ValueError("YouTrack teardown is missing per-run issues: " + ", ".join(missing))

    base_url = url[:-1] if url.endswith("/") else url
    send = opener or _urllib_opener(token)
    tag_name = _youtrack_tag_name(run_id)
    failures = []
    for name in YOUTRACK_ISSUE_SUMMARIES:
        status, _ = send("POST", f"{base_url}/api/commands?fields=issues(idReadable)", {
            "query": f"tag {tag_name} State: Done", "issues": [{"idReadable": fixtures[name]}],
        })
        if not 200 <= status < 300:
            failures.append(name)
    try:
        youtrack_tag("delete", run_id, url, token, send)
    except (ValueError, OSError):
        failures.append("run tag")
    if failures:
        raise ValueError("YouTrack teardown failed for: " + ", ".join(failures))
    print(f"teardown youtrack-clerk {run_id}: per-run issues set to Done and tag removed")


def _reset_project(step_number, name, env_value, project, request):
    if not env_value(name).startswith("Acceptance"): raise ValueError(f"step {step_number} refuses to reset {name}")
    project_id = project(name)
    for _ in range(40):
        rows = request("GET", f"/projects/{project_id}/tasks?per_page=50") or []
        if not rows: break
        for row in rows: request("DELETE", f"/tasks/{row['id']}")
    else: raise ValueError(f"step {step_number} could not empty {name}")


def seed(suite, run_id, base_url, token, seeds_dir=DEFAULT_SEEDS_DIR,
         opener=None, environ=None, now=None):
    """Create a suite's seed steps in order and print its step count."""
    seed_file = Path(seeds_dir) / f"{suite}.yaml"
    if not seed_file.exists(): print(f"seed {suite}: no seed file"); return 0
    env = os.environ if environ is None else environ
    api_root, send = base_url.rstrip("/") + "/api/v1", opener or _urllib_opener(token)
    cache, ids, context = {}, {}, {"number": 0, "key": "<none>"}

    def request(method, path, body=None):
        try: status, data = send(method, api_root + path, body)
        except Exception: raise ValueError(f"step {context['number']} key {context['key']} {method} {path} request failed") from None
        if not 200 <= status < 300: raise ValueError(f"step {context['number']} key {context['key']} {method} {path} status {status}")
        return data
    def cached(key, load):
        if key not in cache: cache[key] = load()
        return cache[key]
    def env_value(name):
        value = env.get(name)
        if not value: raise ValueError(f"missing environment variable {name}")
        return value
    def project(name):
        title = env_value(name)
        path = "/projects?" + urlencode({"s": title, "per_page": 50})
        return cached(("project", title), lambda: _exact(request("GET", path), "title", title, f"project {name}"))
    def view(name):
        project_id = project(name)
        def load():
            rows = request("GET", f"/projects/{project_id}/views") or []
            matches = [row for row in rows if isinstance(row, dict) and row.get("view_kind") == "kanban"]
            if len(matches) != 1: raise ValueError(f"kanban view for {name} must match exactly one result")
            return int(matches[0]["id"])
        return cached(("view", project_id), load)
    def resolve(expression):
        if expression == "RUN": return run_id
        kind, separator, argument = expression.partition(":")
        if not separator: raise ValueError(f"unknown placeholder kind {kind}")
        if kind == "env": return env_value(argument)
        if kind == "project": return project(argument)
        if kind == "view": return view(argument)
        if kind == "bucket":
            name, separator, title = argument.partition(":")
            if not separator: raise ValueError("bucket placeholder needs a project name and title")
            project_id, view_id = project(name), view(name)
            path = f"/projects/{project_id}/views/{view_id}/buckets"
            return cached(("bucket", project_id, view_id, title),
                          lambda: _exact(request("GET", path), "title", title, f"bucket {title}"))
        if kind == "label":
            title = argument
            def load():
                path = "/labels?" + urlencode({"s": title, "per_page": 50})
                matches = [row for row in request("GET", path) or []
                           if isinstance(row, dict) and row.get("title") == title]
                if len(matches) > 1: raise ValueError(f"label {title} must match at most one result")
                if matches: return int(matches[0]["id"])
                created = request("PUT", "/labels", {"title": title})
                if not isinstance(created, dict) or "id" not in created:
                    raise ValueError("created label response has no id")
                return int(created["id"])
            return cached(("label", title), load)
        if kind == "user":
            username = env_value(argument)
            path = "/users?" + urlencode({"s": username})
            return cached(("user", username), lambda: _exact(
                request("GET", path), "username", username, f"user {argument}"))
        if kind == "id":
            if argument not in ids: raise ValueError(f"unknown id key {argument}")
            return ids[argument]
        if kind == "date":
            match = re.fullmatch(r"([+-])(\d+)([dh])", argument)
            if not match: raise ValueError(f"invalid date placeholder {argument}")
            moment = now if now is not None else datetime.now(timezone.utc)
            if moment.tzinfo is None: moment = moment.replace(tzinfo=timezone.utc)
            amount = int(match.group(2)) * (1 if match.group(1) == "+" else -1)
            delta = timedelta(days=amount) if match.group(3) == "d" else timedelta(hours=amount)
            return (moment + delta).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        raise ValueError(f"unknown placeholder kind {kind}")
    def substitute(value):
        if isinstance(value, list): return [substitute(item) for item in value]
        if isinstance(value, dict): return {str(substitute(key)): substitute(item) for key, item in value.items()}
        if not isinstance(value, str): return value
        while True:
            match = _PLACEHOLDER.search(value)
            if match is None: return value
            replacement = resolve(match.group(1))
            if match.start() == 0 and match.end() == len(value): return replacement
            value = value[:match.start()] + str(replacement) + value[match.end():]

    steps = yaml.safe_load(seed_file.read_text(encoding="utf-8"))
    if not isinstance(steps, list): raise ValueError("seed file must contain a YAML list")
    for number, step in enumerate(steps, 1):
        if not isinstance(step, dict): raise ValueError(f"step {number} must be a mapping")
        key, method = step.get("key"), step.get("method")
        context.update(number=number, key=key if key is not None else "<none>")
        if "reset" in step:  # empty an acceptance project so every run starts from the same state
            _reset_project(number, step["reset"], env_value, project, request)
            continue
        if method not in {"PUT", "POST", "GET", "DELETE"}: raise ValueError(f"step {number} has an unsupported method")
        path = substitute(step.get("path"))
        if not isinstance(path, str): raise ValueError(f"step {number} path must be a string")
        body = substitute(step["json"]) if "json" in step else None
        data = request(method, path, body)
        # Label, relation, assignee and bucket writes answer without an id: their key only names the step.
        if key is not None and isinstance(data, dict) and "id" in data: ids[key] = int(data["id"])
    print(f"seed {suite} {run_id}: {len(steps)} steps")
    return len(steps)


def teardown(suite, run_id, base_url, token, seeds_dir=DEFAULT_SEEDS_DIR, opener=None, environ=None):
    """Run only a suite's reset steps so its test projects start empty."""
    seed_file = Path(seeds_dir) / f"{suite}.yaml"
    if not seed_file.exists(): print(f"teardown {suite}: no seed file"); return 0
    env = os.environ if environ is None else environ
    api_root, send = base_url.rstrip("/") + "/api/v1", opener or _urllib_opener(token)
    cache = {}

    def request(method, path, body=None):
        try: status, data = send(method, api_root + path, body)
        except Exception: raise ValueError(f"teardown {suite} {method} {path} request failed") from None
        if not 200 <= status < 300: raise ValueError(f"teardown {suite} {method} {path} status {status}")
        return data
    def env_value(name):
        value = env.get(name)
        if not value: raise ValueError(f"missing environment variable {name}")
        return value
    def project(name):
        title = env_value(name)
        path = "/projects?" + urlencode({"s": title, "per_page": 50})
        if ("project", title) not in cache:
            cache[("project", title)] = _exact(request("GET", path), "title", title, f"project {name}")
        return cache[("project", title)]

    steps = yaml.safe_load(seed_file.read_text(encoding="utf-8"))
    if not isinstance(steps, list): raise ValueError("seed file must contain a YAML list")
    resets = 0
    for number, step in enumerate(steps, 1):
        if not isinstance(step, dict): raise ValueError(f"step {number} must be a mapping")
        if "reset" in step:
            _reset_project(number, step["reset"], env_value, project, request)
            resets += 1
    print(f"teardown {suite} {run_id}: {resets} reset steps")
    return resets


def main():
    if len(sys.argv) == 4 and sys.argv[1] == "--close-issue" and sys.argv[2] == "youtrack-clerk":
        names = ("YOUTRACK_SEED_URL", "YOUTRACK_SEED_TOKEN", "CLERK_PROJECT")
        missing = [name for name in names if not os.environ.get(name)]
        if missing:
            print("missing environment variable " + ", ".join(missing), file=sys.stderr)
            return 2
        try:
            print(youtrack_close_issue(sys.argv[3], *(os.environ[name] for name in names)))
        except (ValueError, OSError) as error: print(str(error), file=sys.stderr); return 1
        return 0
    if len(sys.argv) == 4 and sys.argv[1] == "--seed-issues" and sys.argv[2] == "youtrack-clerk":
        names = ("YOUTRACK_SEED_URL", "YOUTRACK_SEED_TOKEN", "CLERK_PROJECT")
        missing = [name for name in names if not os.environ.get(name)]
        if missing:
            print("missing environment variable " + ", ".join(missing), file=sys.stderr)
            return 2
        try:
            fixtures = youtrack_seed_issues(sys.argv[3], *(os.environ[name] for name in names))
            print(json.dumps(fixtures, sort_keys=True))
        except (ValueError, OSError) as error: print(str(error), file=sys.stderr); return 1
        return 0
    if len(sys.argv) in {4, 5} and sys.argv[1] == "--teardown":
        is_teardown = True
        suite, run_id = sys.argv[2:4]
    elif len(sys.argv) == 3:
        is_teardown = False
        suite, run_id = sys.argv[1:]
    else:
        print("usage: acceptance_seed.py <suite> <run_id> | acceptance_seed.py --teardown <suite> <run_id>"
              " <fixture-json> | acceptance_seed.py --seed-issues youtrack-clerk <run_id>"
              " | acceptance_seed.py --close-issue youtrack-clerk <run_id>", file=sys.stderr)
        return 2
    if suite == "youtrack-clerk":
        missing = [name for name in ("YOUTRACK_SEED_URL", "YOUTRACK_SEED_TOKEN") if not os.environ.get(name)]
        if missing:
            print("missing environment variable " + ", ".join(missing), file=sys.stderr)
            return 2
        try:
            if is_teardown:
                if len(sys.argv) != 5:
                    raise ValueError("YouTrack teardown requires the per-run fixture JSON")
                youtrack_teardown_issues(json.loads(sys.argv[4]), run_id,
                                         os.environ["YOUTRACK_SEED_URL"], os.environ["YOUTRACK_SEED_TOKEN"])
            else:
                youtrack_tag("create", run_id, os.environ["YOUTRACK_SEED_URL"], os.environ["YOUTRACK_SEED_TOKEN"])
        except (ValueError, OSError) as error: print(str(error), file=sys.stderr); return 1
        return 0
    if not (DEFAULT_SEEDS_DIR / f"{suite}.yaml").exists():
        print(f"{'teardown' if is_teardown else 'seed'} {suite}: no seed file"); return 0
    missing = [name for name in ("ACCEPTANCE_SEED_URL", "ACCEPTANCE_SEED_TOKEN") if not os.environ.get(name)]
    if missing:
        print("missing environment variable " + ", ".join(missing), file=sys.stderr)
        return 2
    try:
        action = teardown if is_teardown else seed
        action(suite, run_id, os.environ["ACCEPTANCE_SEED_URL"], os.environ["ACCEPTANCE_SEED_TOKEN"])
    except Exception as error: print(str(error), file=sys.stderr); return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
