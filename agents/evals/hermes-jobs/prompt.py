"""Build the prompt a scheduled Hermes job gets in a live run, with the case's tool results as its last step."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from agents.judges.prompt_body import prompt_body  # noqa: E402

VARIABLE = re.compile(r"\{\{\s*(\w+).*?\}\}|\$\{(\w+)\}")
SYSTEM = ("auto-ai-agent/autonomous-base.md", "agents/hermes/base.md", "agents/hermes/slack-output.md")
FOOTER = ("auto-ai-agent/hermes-direct-cron-contract.md", "auto-ai-agent/hermes-direct-cron-delivery-silent.md")


def fill_templates(text):
    """Put a neutral word made from its name in place of each template variable."""
    return VARIABLE.sub(lambda m: (m[1] or m[2]).removeprefix("hermes_agent_").replace("_", "-").lower(), text)


def get_prompt(context):
    case = context["vars"]
    # A clerk runs on its own rendered prompt alone, every other agent on the shared texts.
    system = [f"agents/hermes/{case['agent']}.prompt.md"] if "agent" in case else SYSTEM
    # A caller's request reaches a clerk as it is; a scheduled job carries the shared rules for unattended runs.
    user = [case["request"]] if "request" in case else map(prompt_body, (f"auto-ai-agent/{case['job_file']}", *FOOTER))
    return json.dumps([
        {"role": "system", "content": "\n\n".join(map(prompt_body, system))},
        {"role": "user", "content": "\n\n".join([
            *map(fill_templates, user),
            f"All tool calls of this run are done. Their results:\n{case['tool_results']}",
            "Give your final answer now.",
        ])},
    ])
