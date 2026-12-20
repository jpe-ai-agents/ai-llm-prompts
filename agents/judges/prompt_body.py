"""Model the render's prompt-body expansion so judges compare sources with the generated Hermes files."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
STATUS_MARKER = "<!-- status-scale -->"
OUTPUT_FORMAT_MARKER = "<!-- output-format -->"
SLACK_OUTPUT_MARKER = "<!-- slack-output -->"


def status_sentence() -> str:
    # The rendered Slack fragment carries the sentence that replaces the marker; check-hermes proves it matches the scale.
    rendered = (ROOT / "agents/hermes/slack-output.md").read_text(encoding="utf-8")
    return next(line[2:] for line in rendered.splitlines() if line.startswith("- Status lines:"))


def prompt_body(path: str) -> str:
    """Return a prompt source's body with its frontmatter stripped and its markers expanded as the render does."""
    body = (ROOT / path).read_text(encoding="utf-8")
    if body.startswith("---\n"):
        body = body.split("\n---\n", 1)[1]
    body = body.strip()
    if SLACK_OUTPUT_MARKER in body:
        body = body.replace(SLACK_OUTPUT_MARKER, prompt_body("agents/prompts/shared/slack-output.md"))
    if OUTPUT_FORMAT_MARKER in body:
        body = body.replace(OUTPUT_FORMAT_MARKER, prompt_body("agents/prompts/shared/output-format.md"))
    return body.replace(STATUS_MARKER, status_sentence())
