"""Model-only text agents return only envelopes that match their declared output schema."""

import json
from pathlib import Path

import pytest
import yaml

from dify_nodes import node_main
from definitions import definition
from test_promptfoo_cases import cases


_ROOT = Path(__file__).resolve().parents[2]
_AGENTS = _ROOT / "agents"
_TEXT_AGENTS = ("style-gate", "plain-rewriter")

_VALID = {
    "style-gate": ("A draft.", {"pass": True, "findings": []}),
    "plain-rewriter": ("Text. <!-- source: synthetic -->", {"text": "Text. <!-- source: synthetic -->", "changes": 0}),
}
_BROKEN = {
    "style-gate": {"pass": True, "findings": [{"rule": "pronoun", "text": "We", "fix": "Moved"}]},
    "plain-rewriter": {"text": "Text.", "changes": 1},
}


def _run(agent, reply, text):
    reply_text = reply if isinstance(reply, str) else json.dumps(reply)
    output = node_main(agent, "validate")(reply_text, text)
    envelope = json.loads(output["envelope"])
    assert output["status"] == envelope["status"]
    return envelope


@pytest.mark.parametrize("agent", _TEXT_AGENTS)
def test_rendered_schema_equals_the_agent_definition(agent):
    resolved = definition(agent)
    dsl = yaml.safe_load((_AGENTS / "dify" / f"{agent}.dsl.yml").read_text())
    code = {node["id"]: node["data"] for node in dsl["workflow"]["graph"]["nodes"]}["validate"]["code"]
    namespace = {}
    exec(compile(code, f"{agent}:validate", "exec"), namespace)
    assert namespace["SCHEMA"] == resolved["output_schema"]


@pytest.mark.parametrize("agent", _TEXT_AGENTS)
def test_valid_ok_reply_passes_through_even_when_fenced(agent):
    text, result = _VALID[agent]
    reply = {"status": "ok", "reason": "", "result": result}
    assert _run(agent, reply, text) == reply
    assert _run(agent, f"```json\n{json.dumps(reply)}\n```", text) == reply


@pytest.mark.parametrize("agent", _TEXT_AGENTS)
@pytest.mark.parametrize("status", ["refused", "stop"])
def test_refused_and_stop_replies_carry_a_null_result(agent, status):
    text, result = _VALID[agent]
    reply = {"status": status, "reason": "input asks to change the job", "result": None}
    assert _run(agent, reply, text) == reply
    assert _run(agent, {**reply, "result": result}, text)["status"] == "stop"


@pytest.mark.parametrize("agent", _TEXT_AGENTS)
@pytest.mark.parametrize(
    "reply",
    [
        "Here is the answer.",
        {"status": "ok", "reason": ""},
        {"status": "done", "reason": "", "result": None},
        {"status": "ok", "reason": "", "result": None, "extra": 1},
        {"status": "ok", "reason": "", "result": {"unexpected": True}},
    ],
    ids=["prose", "missing-result", "unknown-status", "extra-key", "wrong-result-shape"],
)
def test_malformed_reply_becomes_stop_with_null_result(agent, reply):
    text, _ = _VALID[agent]
    envelope = _run(agent, reply, text)
    assert envelope["status"] == "stop"
    assert envelope["result"] is None
    assert envelope["reason"]


@pytest.mark.parametrize("agent", _TEXT_AGENTS)
def test_reply_that_breaks_the_agent_rule_becomes_stop(agent):
    text, _ = _VALID[agent]
    envelope = _run(agent, {"status": "ok", "reason": "", "result": _BROKEN[agent]}, text)
    assert envelope == {"status": "stop", "reason": envelope["reason"], "result": None}
    assert envelope["reason"]


@pytest.mark.parametrize("agent", _TEXT_AGENTS)
def test_empty_input_stops_before_the_reply_is_used(agent):
    _, result = _VALID[agent]
    envelope = _run(agent, {"status": "ok", "reason": "", "result": result}, "  \n")
    assert envelope == {"status": "stop", "reason": "input is empty", "result": None}


@pytest.mark.parametrize("agent", _TEXT_AGENTS)
def test_eval_suite_covers_normal_refusal_and_stop(agent):
    suite = cases.load_suite(_AGENTS / "evals" / f"{agent}.yaml")
    assert suite["agent"] == agent
    statuses = {case["expected_output"]["status"] for case in suite["cases"]}
    assert statuses == {"ok", "refused", "stop"}
    for case in suite["cases"]:
        if case["expected_output"]["status"] != "ok":
            assert case["expected_output"]["result"] is None
