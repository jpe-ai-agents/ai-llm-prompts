"""The per-metric status scale is defined once, in the shared slack-reporting fragment."""

from pathlib import Path
import re
import subprocess

import yaml


ROOT = Path(__file__).resolve().parents[2]
SCALE = ROOT / "auto-ai-agent" / "slack-reporting" / "metric-scale.md"
CANONICAL = (
    "Status lines: one component and one metric per line, each starting with one mark from this scale, worst to best: "
    "🔴 🔺 🟥 🔸 🔶 🟧 🟠 🟨 🟡 🟩 🟢. Each metric sets its own thresholds for the marks. "
    "Example, for a share of target where 100% is ideal: 🔴 under 1%, 🔺 1 to 5%, 🟥 5 to 10%, 🔸 10 to 20%, "
    "🔶 20 to 30%, 🟧 30 to 40%, 🟠 40 to 50%, 🟨 50 to 65%, 🟡 65 to 80%, 🟩 80 to 100%, "
    "🟢 at or above target (when lower is better, share = target ÷ value). "
    "Lines without a value use ⚪ unmeasured, ⚫ down or off, 🟤 stale data, 🔵 informational, 🟣 waiting on the operator. "
    "Work items use 🟢 live, 🟩 merged, 🟡 in review, 🟠 in progress, 🔴 blocked, 🟣 waiting on the operator, "
    "⚪ not started. A trend line of a percentage whose ideal is 100% is drawn on a fixed 0 to 100% axis, "
    "so a flat line near 0% still shows the gap."
)
SCALE_ORDER = ["🔴", "🔺", "🟥", "🔸", "🔶", "🟧", "🟠", "🟨", "🟡", "🟩", "🟢"]
EXAMPLE_BANDS = [
    [0, "🔴"],
    [1, "🔺"],
    [5, "🟥"],
    [10, "🔸"],
    [20, "🔶"],
    [30, "🟧"],
    [40, "🟠"],
    [50, "🟨"],
    [65, "🟡"],
    [80, "🟩"],
    [100, "🟢"],
]
UNMEASURED = "⚪"
BOUNDARY_CASES = [
    (0, "🔴"),
    (0.99, "🔴"),
    (1, "🔺"),
    (5, "🟥"),
    (10, "🔸"),
    (20, "🔶"),
    (30, "🟧"),
    (40, "🟠"),
    (50, "🟨"),
    (65, "🟡"),
    (80, "🟩"),
    (99.9, "🟩"),
    (100, "🟢"),
    (150, "🟢"),
]
CONSUMERS = [
    ROOT / "auto-ai-agent" / "instructions" / "agentsmd" / "rules" / "agent-notifications.md",
    ROOT / "agents" / "hermes" / "slack-output.md",
    ROOT / "agents" / "prompts" / "shared" / "slack-output.md",
    ROOT / "agents" / "hermes" / "slack-clerk.soul.md",
    ROOT / "agents" / "prompts" / "hermes" / "slack-clerk.md",
]
# agent-notifications.md carries the bold "Status lines:" label, so its sentence omits the leading words.
LABEL_PREFIX = "Status lines: "
# Retired scales and rules. Built from fragments so this file does not match its own guard.
RETIRED = (
    "🔴" + "🟠",
    "🟡" + "🟢 75",
    "⚫" + "⚫ unmeasured",
    "🔴" + "🔴 under 1%",
    "🟢 on target",
    "one mark for the metric's share",
)
THIS_FILE = Path(__file__).resolve().relative_to(ROOT).as_posix()


def normalize(text):
    return re.sub(r"\s+", " ", text.replace("**", "")).strip()


def scale_contract():
    opening, metadata, body = SCALE.read_text().split("---\n", 2)
    assert opening == "", "file must open with YAML frontmatter"
    block = re.search(r"```yaml\n(.*?)```", body, re.DOTALL)
    assert block, "machine-readable metric scale block required"
    return yaml.safe_load(metadata), yaml.safe_load(block.group(1)), body


def mark_for(percent, bands):
    mark = None
    for band in bands:
        if percent >= band["from_percent"]:
            mark = band["mark"]
    return mark


def test_metric_scale_is_a_shared_fragment():
    frontmatter, _, _ = scale_contract()
    assert frontmatter["type"] == "LLM Prompt Fragment"
    assert frontmatter["resource"] == "prompt://dryvist/auto-ai-agent/slack-reporting/metric-scale"
    assert frontmatter["render"]["frontmatter"] == "strip"


def test_scale_is_eleven_distinct_marks_worst_to_best():
    _, contract, _ = scale_contract()
    scale = contract["metric_scale"]["scale"]
    assert scale == SCALE_ORDER
    assert len(scale) == 11
    assert len(set(scale)) == 11


def test_example_bands_follow_the_scale_order_and_axis_is_machine_readable():
    _, contract, _ = scale_contract()
    scale = contract["metric_scale"]
    bands = scale["example_share_of_target_bands"]
    assert [[band["from_percent"], band["mark"]] for band in bands] == EXAMPLE_BANDS
    assert [band["mark"] for band in bands] == SCALE_ORDER
    assert [band["from_percent"] for band in bands] == sorted(band["from_percent"] for band in bands)
    assert scale["unmeasured"] == UNMEASURED
    assert scale["percent_trend_axis"] == [0, 100]


def test_boundary_shares_map_to_one_mark_each_under_the_example_bands():
    _, contract, _ = scale_contract()
    bands = contract["metric_scale"]["example_share_of_target_bands"]
    for percent, mark in BOUNDARY_CASES:
        assert mark_for(percent, bands) == mark, f"{percent}% should be {mark}"


def test_summary_is_the_canonical_sentence_and_the_body_states_it():
    _, contract, body = scale_contract()
    assert contract["metric_scale"]["summary"] == CANONICAL
    assert CANONICAL in normalize(body)


def test_each_consumer_carries_the_canonical_sentence():
    for path in CONSUMERS:
        text = normalize(path.read_text())
        expected = CANONICAL.removeprefix(LABEL_PREFIX) if path.name == "agent-notifications.md" else CANONICAL
        assert expected in text, f"{path.relative_to(ROOT)} drifted from {SCALE.name}"


def test_no_tracked_file_keeps_the_retired_scale_or_per_line_rule():
    tracked = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.split()
    stale = []
    for name in tracked:
        path = ROOT / name
        if name == THIS_FILE or not path.is_file():
            continue
        text = path.read_bytes().decode("utf-8", errors="ignore")
        stale.extend(f"{name}: {marker}" for marker in RETIRED if marker in text)
    assert not stale, f"retired status scale remains in {stale}"
