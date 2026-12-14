"""The queue-hygiene skills stay tool-neutral and share one difficulty scale."""

from pathlib import Path
import re
import subprocess

import yaml


ROOT = Path(__file__).resolve().parents[2]
GROUP = ROOT / "automation" / "queue-hygiene"
SCALE = "difficulty-scale.md"
LEVELS = ("trivial", "easy", "moderate", "hard")
SCALE_DEFINITIONS = {
    "trivial": "One mechanical step with nothing to decide, finished in a few minutes.",
    "easy": "One small change in one place, with a clear way to check it.",
    "moderate": "A few coordinated changes in more than one place, each checkable on its own.",
    "hard": "Design work, or a change whose full extent stays unknown until the work starts.",
}
REQUIRED_FIELDS = (
    "type", "title", "description", "resource", "tags", "timestamp",
    "status", "consumers", "render", "source_history",
)
# Strings a tool-neutral queue skill never name: tracker and chat products, runtimes, and hosts.
PRODUCTS = (
    "github", "gitlab", "jira", "vikunja", "zammad", "youtrack", "asana",
    "trello", "bugzilla", "redmine", "slack", "dify", "hermes", "langflow",
    "promptfoo", "openbao", "gomplate",
)
THIS_FILE = Path(__file__).resolve().relative_to(ROOT).as_posix()


def prompts():
    return sorted(path for path in GROUP.glob("*.md") if path.name != "index.md")


def contract(path):
    opening, metadata, body = path.read_text(encoding="utf-8").split("---\n", 2)
    assert opening == "", f"{path.name} must open with YAML frontmatter"
    return yaml.safe_load(metadata), body


def tracked_files():
    listed = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.split()
    return [name for name in listed if (ROOT / name).is_file() and name != THIS_FILE]


def test_scale_defines_exactly_the_four_levels_with_a_definition_and_an_example():
    _, body = contract(GROUP / SCALE)
    rows = re.findall(r"^\| `difficulty: ([a-z]+)` \| (.*?) \| (.*?) \|$", body, re.M)
    assert tuple(row[0] for row in rows) == LEVELS
    for level, definition, example in rows:
        assert definition == SCALE_DEFINITIONS[level], (level, definition)
        assert example.endswith("."), level
        assert "difficulty" not in definition.lower(), f"{level} defines itself with the label form"


def test_scale_states_one_label_form_used_on_items_and_pull_requests_alike():
    _, body = contract(GROUP / SCALE)
    assert "pull request" in body and "tracker item" in body
    assert "difficulty: <level>" in body, "the abstract label form is named once"
    for level in LEVELS:
        assert body.count(f"`difficulty: {level}`") >= 1, level


def test_scale_definitions_live_only_in_the_scale():
    _, body = contract(GROUP / SCALE)
    definitions = {
        re.sub(r"\s+", " ", row) for row in re.findall(r"^\| `difficulty: [a-z]+` \| (.*?) \| .*? \|$", body, re.M)
    }
    restated = []
    for name in tracked_files():
        if name == f"automation/queue-hygiene/{SCALE}":
            continue
        text = re.sub(r"\s+", " ", (ROOT / name).read_bytes().decode("utf-8", errors="ignore"))
        restated.extend(f"{name}: {definition[:40]}" for definition in definitions if definition in text)
    assert not restated, f"other files restate the scale definitions: {restated}"


def test_okf_frontmatter_matches_the_group_layout_with_unique_resources():
    resources = set()
    for path in prompts():
        meta, _ = contract(path)
        for field in REQUIRED_FIELDS:
            assert meta.get(field) is not None, (path.name, field)
        assert meta["type"] in ("LLM Prompt", "LLM Prompt Fragment"), path.name
        assert meta["resource"] == f"prompt://dryvist/automation/queue-hygiene/{path.stem}", path.name
        assert meta["render"]["engine"] == "literal" and meta["render"]["frontmatter"] == "strip", path.name
        assert meta["resource"] not in resources, path.name
        resources.add(meta["resource"])


def test_skills_name_no_product():
    for path in [*prompts(), GROUP / "index.md"]:
        text = path.read_text(encoding="utf-8").casefold()
        for product in PRODUCTS:
            assert product not in text, f"{path.name} names {product}"


def test_skills_refer_to_the_tracker():
    for path in prompts():
        assert "tracker" in contract(path)[1].casefold(), path.name


def test_categorize_labels_type_area_and_difficulty_from_the_scale():
    _, body = contract(GROUP / "categorize-and-label.md")
    assert SCALE in body, "the skill must apply the shared scale, not a local one"
    assert "`type: " in body and "`area:" in body
    for level in LEVELS:
        assert f"`difficulty: {level}`" in body
    assert "exactly one" in body.casefold()
    assert "at most 10 items per run" in body, "the run caps the items it changes"
    assert "stop and report" in body.casefold(), "the skill stops and reports when the cap is reached"


def test_duplicates_search_and_close_contract():
    _, body = contract(GROUP / "find-duplicates.md")
    lowered = body.casefold()
    for searched in ("title", "key terms", "linked"):
        assert searched in lowered, searched
    assert "recently closed" in lowered, "the search covers closed duplicates too"
    assert "result cap" in lowered, "the search stops at the tracker's cap"
    assert "at most 10 items per run" in lowered, "the run caps the items it changes"
    assert "stop and report" in lowered, "the skill stops and reports when the cap is reached"
    assert re.search(r"close the newer", lowered)
    assert "never close the original" in lowered
    assert "duplicate relation" in lowered, "the pair is linked before closing"
    assert "comment on the newer item" in lowered, "the close references the older item"
    assert "read both items" in lowered, "nothing closes before both items are read"
    assert "evidence for the match" in lowered, "the closing comment records why the pair matches"


def test_stale_closure_contract():
    _, body = contract(GROUP / "close-stale.md")
    assert "Closing as stale:" in body and "Evidence:" in body and "Reopen" in body
    assert "What stays open" in body, "the skill bounds what may close"
    assert "unresolved safety or security report" in body.casefold()
    assert "cannot prove is stale stays open" in body
    assert "at most 10 items per run" in body.casefold(), "the run caps the items it closes"
    assert "stop and report" in body.casefold(), "the skill stops and reports when the cap is reached"
    assert "duplicate" in body.casefold(), "duplicates close through the duplicates skill"


def test_group_index_links_every_prompt_once_and_the_catalog_links_the_group():
    index = GROUP / "index.md"
    linked = [(index.parent / target).resolve() for target in re.findall(r"\]\(([^)]+)\)", index.read_text())]
    for path in prompts():
        assert linked.count(path.resolve()) == 1, path.name
    catalog = (ROOT / "automation" / "index.md").read_text(encoding="utf-8")
    assert "](queue-hygiene/index.md)" in catalog
