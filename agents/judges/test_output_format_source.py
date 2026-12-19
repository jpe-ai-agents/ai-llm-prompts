"""Slack post size rules have one canonical prompt source."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SLACK_OUTPUT = Path("shared/slack-output.md")
SIZE_RULE = re.compile(r"\b400\s*[- ]?\s*char(?:acter)?s?\b", re.IGNORECASE)


def test_slack_character_limit_has_one_canonical_prompt_source():
    sources = (ROOT / "agents/prompts").rglob("*.md")
    occurrences = [
        path.relative_to(ROOT / "agents/prompts").as_posix()
        for path in sources
        if SIZE_RULE.search(path.read_text(encoding="utf-8"))
    ]

    assert occurrences == [SLACK_OUTPUT.as_posix()]
