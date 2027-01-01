"""Build the prompt a scheduled Hermes job gets in a live run, with the case's tool results as its last step."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from agents.judges.prompt_body import prompt_body  # noqa: E402

VARIABLE = re.compile(r"\{\{\s*(\w+).*?\}\}|\$\{(\w+)\}")
BLOCK = re.compile(r"\{%.*?%\}\n?")
# Variables whose value is a text of this repository; every other one stands for a short value such as a name or a path.
FRAGMENTS = {
    "hermes_agent_assistant_exclusion_clause": "auto-ai-agent/hermes-assistant-exclusion-clause.md",
    "hermes_agent_ai_news_interests": "auto-ai-agent/hermes-ai-news-interests.md",
    "hermes_agent_pepper_card_prompt": "auto-ai-agent/hermes-pepper-card.md",
}
SYSTEM = ("auto-ai-agent/autonomous-base.md", "agents/hermes/base.md", "agents/hermes/slack-output.md")
FOOTER = ("auto-ai-agent/hermes-direct-cron-contract.md", "auto-ai-agent/hermes-direct-cron-delivery-silent.md")


def fill_templates(text):
    """Fill each template variable with its text, or with a neutral word made from its name; keep the body of a condition."""
    def value(m):
        name = m[1] or m[2]
        return prompt_body(FRAGMENTS[name]) if name in FRAGMENTS else name.removeprefix("hermes_agent_").replace("_", "-").lower()
    return VARIABLE.sub(value, BLOCK.sub("", text))


def get_prompt(context):
    case = context["vars"]
    # A clerk runs on its own rendered prompt alone, every other agent on the shared texts.
    system = [f"agents/hermes/{case['agent']}.prompt.md"] if "agent" in case else SYSTEM
    # A caller's request reaches a clerk as it is; a scheduled job carries the shared rules for unattended runs.
    # A deployment can append a line to a job's text, such as the web address of the job's app.
    user = [case["request"]] if "request" in case else [
        *(fill_templates(prompt_body(path)) for path in (f"auto-ai-agent/{case['job_file']}", *FOOTER)),
        *filter(None, [case.get("prompt_tail")]),
    ]
    return json.dumps([
        {"role": "system", "content": "\n\n".join(map(prompt_body, system))},
        {"role": "user", "content": "\n\n".join([
            *user,
            f"All tool calls of this run are done. Their results:\n{case['tool_results']}",
            "Give your final answer now.",
        ])},
    ])
