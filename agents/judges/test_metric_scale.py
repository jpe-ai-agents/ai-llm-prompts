"""The per-metric status scale is defined once, in the shared reporting fragment's machine-readable block."""

from pathlib import Path
import re
import struct
import subprocess

import yaml


ROOT = Path(__file__).resolve().parents[2]
SCALE = ROOT / "auto-ai-agent" / "reporting" / "metric-scale.md"
SCALE_EMOJI = ROOT / "auto-ai-agent" / "reporting" / "scale-emoji"
RESOURCE = "prompt://dryvist/auto-ai-agent/reporting/metric-scale"
MARKER = "<!-- status-scale -->"
PROMPT_SOURCES = [
    ROOT / "agents" / "prompts" / "shared" / "output-format.md",
]
GENERATED = [
    ROOT / "agents" / "hermes" / "slack-output.md",
    ROOT / "agents" / "hermes" / "slack-clerk.prompt.md",
]
LINKED_RULE = ROOT / "auto-ai-agent" / "instructions" / "agentsmd" / "rules" / "agent-notifications.md"
# Generated trees: their text is the render output, and check-hermes and check-dify prove it matches the source.
GENERATED_TREES = ("agents/hermes/", "agents/dify/")
GENERATED_FILES = ("agents/sim/*.json", "agents/langflow/*.json")
THIS_FILE = Path(__file__).resolve().relative_to(ROOT).as_posix()
# Boundary inputs, as (share of target in percent, index of the band they fall in). Marks are read from the block.
BOUNDARY_CASES = [
    (0, 0),
    (0.99, 0),
    (1, 1),
    (5, 2),
    (10, 3),
    (20, 4),
    (30, 5),
    (40, 6),
    (50, 7),
    (65, 8),
    (80, 9),
    (99.9, 9),
    (100, 10),
    (150, 10),
]


def scale_contract():
    opening, metadata, body = SCALE.read_text(encoding="utf-8").split("---\n", 2)
    assert opening == "", "file must open with YAML frontmatter"
    block = re.search(r"```yaml\n(.*?)```", body, re.DOTALL)
    assert block, "machine-readable metric scale block required"
    return yaml.safe_load(metadata), yaml.safe_load(block.group(1))["metric_scale"]


def labelled_marks(scale):
    return [f"{item['mark']} {item['label']}" for key in ("no_value", "work_items") for item in scale[key]]


def band_index(percent, starts):
    index = None
    for i, start in enumerate(starts):
        if percent >= start:
            index = i
    return index


def test_metric_scale_is_a_shared_fragment():
    frontmatter, _ = scale_contract()
    assert frontmatter["type"] == "LLM Prompt Fragment"
    assert frontmatter["resource"] == RESOURCE
    assert frontmatter["render"]["frontmatter"] == "strip"


def test_scale_is_eleven_distinct_marks_worst_to_best():
    _, scale = scale_contract()
    assert len(scale["scale"]) == 11
    assert len(set(scale["scale"])) == 11


def test_slack_scale_is_eleven_distinct_marks_index_for_index():
    _, scale = scale_contract()
    assert len(scale["slack_scale"]) == len(scale["scale"]) == 11
    assert len(set(scale["slack_scale"])) == 11
    assert scale["slack_scale"] == [f":scale-{i:02d}:" for i in range(11)]


def test_slack_scale_colours_are_eleven_distinct_hex_values():
    _, scale = scale_contract()
    colours = scale["slack_scale_colors"]
    assert len(colours) == len(scale["slack_scale"]) == 11
    assert len(set(colours)) == 11
    assert all(re.fullmatch(r"#[0-9A-Fa-f]{6}", colour) for colour in colours)


def png_dimensions(path):
    png = path.read_bytes()
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    assert png[12:16] == b"IHDR"
    return struct.unpack(">II", png[16:24])


def test_slack_scale_pngs_match_the_scale_and_preview_dimensions():
    _, scale = scale_contract()
    icons = sorted(SCALE_EMOJI.glob("scale-*.png"))
    assert len(icons) == len(scale["slack_scale"])
    assert [icon.stem for icon in icons] == [f"scale-{i:02d}" for i in range(11)]
    assert all(png_dimensions(icon) == (128, 128) for icon in icons)
    assert png_dimensions(SCALE_EMOJI / "preview.png") == (512, 128)


def test_example_bands_are_one_per_mark_and_start_at_zero_in_order():
    _, scale = scale_contract()
    starts = scale["example_share_of_target_bands"]
    assert len(starts) == len(scale["scale"])
    assert starts[0] == 0
    assert starts == sorted(starts) and len(set(starts)) == len(starts)
    assert scale["percent_trend_axis"] == [0, 100]


def test_boundary_shares_map_to_the_scale_mark_of_their_example_band():
    _, scale = scale_contract()
    starts = scale["example_share_of_target_bands"]
    for percent, index in BOUNDARY_CASES:
        assert band_index(percent, starts) == index, f"{percent}% should fall in band {index}"


def test_prompt_sources_pull_the_rule_through_the_marker_and_the_rule_links_the_scale():
    for path in PROMPT_SOURCES:
        assert path.read_text(encoding="utf-8").count(MARKER) == 1, path.relative_to(ROOT)
    rule = " ".join(LINKED_RULE.read_text(encoding="utf-8").split())
    assert RESOURCE in rule
    assert "start each line with the metric scale's Slack mark" in rule
    assert "`auto-ai-agent/reporting/metric-scale.md`, `slack_scale`" in rule


def test_generated_copies_carry_every_mark_of_the_source_block():
    _, scale = scale_contract()
    for path in GENERATED:
        text = path.read_text(encoding="utf-8")
        assert " ".join(scale["slack_scale"]) in text, path.relative_to(ROOT)
        for pair in labelled_marks(scale):
            assert pair in text, f"{path.relative_to(ROOT)} lacks {pair}"


def test_no_hand_edited_file_restates_the_marks_list():
    _, scale = scale_contract()
    marks = scale["scale"]
    runs = [" ".join(marks[i:i + 3]) for i in range(len(marks) - 2)]
    pairs = labelled_marks(scale)
    tracked = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.split()
    restated = []
    for name in tracked:
        path = ROOT / name
        if name == THIS_FILE or name == SCALE.relative_to(ROOT).as_posix() or not path.is_file():
            continue
        if name.startswith(GENERATED_TREES) or any(Path(name).match(pattern) for pattern in GENERATED_FILES):
            continue
        text = path.read_bytes().decode("utf-8", errors="ignore")
        restated.extend(f"{name}: {run}" for run in runs if run in text)
        restated.extend(f"{name}: {pair}" for pair in pairs if pair in text)
    assert not restated, f"hand-edited files restate the scale: {restated}"
