"""Slack post size rules have one canonical prompt source."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUTPUT_FORMAT = Path("shared/output-format.md")
SIZE_RULE = re.compile(r"\b400\s*[- ]?\s*char(?:acter)?s?\b", re.IGNORECASE)


def test_prompt_sources_do_not_restate_the_400_character_rule():
    sources = (ROOT / "agents/prompts").rglob("*.md")
    repeated = [
        path.relative_to(ROOT / "agents/prompts").as_posix()
        for path in sources
        if path.relative_to(ROOT / "agents/prompts") != OUTPUT_FORMAT
        and SIZE_RULE.search(path.read_text(encoding="utf-8"))
    ]

    assert repeated == []
