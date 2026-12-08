"""The per-metric status scale is defined once, in the shared slack-reporting fragment."""

from pathlib import Path
import re
import subprocess

import yaml


ROOT = Path(__file__).resolve().parents[2]
SCALE = ROOT / "auto-ai-agent" / "slack-reporting" / "metric-scale.md"
CANONICAL = (
    "Status lines: one component and one metric per line, each starting with the mark for the metric's share of its "
    "target: 🔴🔴 under 1%, 🔴🟠 1 to 10%, 🟠🟠 10 to 25%, 🟠🟡 25 to 50%, 🟡🟡 50 to 75%, 🟡🟢 75 to 100%, "
    "🟢🟢 at or above target, ⚫⚫ unmeasured (when lower is better, share = target ÷ value). A trend line of a "
    "percentage whose ideal is 100% is drawn on a fixed 0 to 100% axis, so a flat line near 0% still shows the gap."
)
BANDS = [
    [0, "🔴🔴"],
    [1, "🔴🟠"],
    [10, "🟠🟠"],
    [25, "🟠🟡"],
    [50, "🟡🟡"],
    [75, "🟡🟢"],
    [100, "🟢🟢"],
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


def normalize(text):
    return re.sub(r"\s+", " ", text.replace("**", "")).strip()


def scale_contract():
    opening, metadata, body = SCALE.read_text().split("---\n", 2)
    assert opening == "", "file must open with YAML frontmatter"
    block = re.search(r"```yaml\n(.*?)```", body, re.DOTALL)
    assert block, "machine-readable metric scale block required"
    return yaml.safe_load(metadata), yaml.safe_load(block.group(1)), body


def test_metric_scale_is_a_shared_fragment():
    frontmatter, _, _ = scale_contract()
    assert frontmatter["type"] == "LLM Prompt Fragment"
    assert frontmatter["resource"] == "prompt://dryvist/auto-ai-agent/slack-reporting/metric-scale"
    assert frontmatter["render"]["frontmatter"] == "strip"


def test_metric_scale_bands_axis_and_unmeasured_are_machine_readable():
    _, contract, _ = scale_contract()
    scale = contract["metric_scale"]
    assert [[band["from_percent"], band["mark"]] for band in scale["bands"]] == BANDS
    assert scale["unmeasured"] == "⚫⚫"
    assert scale["percent_trend_axis"] == [0, 100]


def test_summary_is_the_canonical_sentence_and_the_body_states_it():
    _, contract, body = scale_contract()
    assert contract["metric_scale"]["summary"] == CANONICAL
    assert CANONICAL in normalize(body)


def test_each_consumer_carries_the_canonical_sentence():
    for path in CONSUMERS:
        text = normalize(path.read_text())
        expected = CANONICAL.removeprefix(LABEL_PREFIX) if path.name == "agent-notifications.md" else CANONICAL
        assert expected in text, f"{path.relative_to(ROOT)} drifted from {SCALE.name}"


def test_no_tracked_markdown_file_keeps_the_old_green_on_target_rule():
    tracked = subprocess.run(
        ["git", "ls-files", "*.md"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.split()
    stale = [path for path in tracked if "🟢 on target" in (ROOT / path).read_text()]
    assert not stale, f"old per-line rule remains in {stale}"
