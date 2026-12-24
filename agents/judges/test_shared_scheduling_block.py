"""Donna and Pepper carry one shared scheduling block, byte-identical in both surfaces."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
BEGIN = "<!-- shared:scheduling -->"
END = "<!-- /shared:scheduling -->"
BLOCK = re.compile(rf"\n{re.escape(BEGIN)}\n(.*?)\n{re.escape(END)}\n", re.S)
SURFACES = ("auto-ai-agent/donna.md", "auto-ai-agent/pepper.md")
HEADING = "### Reminders, monitors and repeating tasks"
WORD_LIMIT = 260


def scheduling_block(relative):
    text = (ROOT / relative).read_text(encoding="utf-8")
    blocks = BLOCK.findall(text)
    assert len(blocks) == 1, f"{relative} carries the scheduling markers exactly once"
    assert f"{BEGIN}\n{HEADING}" in text, f"{relative} block does not open with the section heading"
    return blocks[0]


def test_each_surface_carries_a_non_empty_scheduling_block():
    for relative in SURFACES:
        body = scheduling_block(relative)
        assert body.strip(), f"{relative} carries an empty scheduling block"
        assert len(body.split()) <= WORD_LIMIT, (
            f"{relative} scheduling block runs {len(body.split())} words, over {WORD_LIMIT}"
        )


def test_the_scheduling_blocks_are_byte_identical():
    bodies = [scheduling_block(relative) for relative in SURFACES]
    assert bodies[0] == bodies[1], "the scheduling block differs between Donna and Pepper"
