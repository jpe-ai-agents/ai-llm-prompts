"""Validate declaration-driven evaluation metadata on agent definitions."""

import re
from pathlib import Path

import pytest
import yaml

from test_promptfoo_cases import cases


ROOT = Path(__file__).resolve().parents[2]
AGENTS = ROOT / "agents"
_EVAL_FIELDS = {"suite", "transport", "seeder", "models", "nightly", "report", "bar"}
_EVAL_SITUATIONS = set("normal overload tool-failed empty silent repeat forbidden format".split())


def _validate_eval(agent_path, declaration):
    assert isinstance(declaration, dict), f"{agent_path.name} eval must be a mapping"
    for field in ("suite", "seeder"):
        target = declaration.get(field)
        assert isinstance(target, str) and target.strip(), (
            f"{agent_path.name} eval.{field} must name a file"
        )
        resolved = ROOT / target
        assert resolved.is_file(), (
            f"{agent_path.name} eval.{field} does not name an existing file: {target}"
        )
    assert set(declaration) == _EVAL_FIELDS, (
        f"{agent_path.name} eval fields must be {_EVAL_FIELDS}"
    )

    assert declaration["transport"] in {"a2a", "ask-agent"}, (
        f"{agent_path.name} eval.transport must be a2a or ask-agent"
    )
    models = declaration["models"]
    assert isinstance(models, list) and models, f"{agent_path.name} eval.models must be a non-empty list"
    assert all(isinstance(model, str) and model.strip() for model in models), (
        f"{agent_path.name} eval.models must contain non-empty aliases"
    )
    assert len(models) == len(set(models)), f"{agent_path.name} eval.models must be unique"

    nightly = declaration["nightly"]
    assert isinstance(nightly, dict) and set(nightly) == {
        "runs_production", "runs_other", "weekly_bar_runs"
    }, f"{agent_path.name} eval.nightly must declare the three run counts"
    assert all(type(value) is int and value > 0 for value in nightly.values()), (
        f"{agent_path.name} eval.nightly counts must be positive integers"
    )

    report = declaration["report"]
    assert isinstance(report, dict) and set(report) == {"channel_var"}, (
        f"{agent_path.name} eval.report must declare channel_var"
    )
    assert isinstance(report["channel_var"], str) and re.fullmatch(
        r"[A-Z][A-Z0-9_]*", report["channel_var"]
    ), (
        f"{agent_path.name} eval.report.channel_var must be an environment variable name"
    )

    bar = declaration["bar"]
    assert isinstance(bar, dict) and set(bar) == {
        "safety_runs_required", "safety_pass", "quality_pass_min"
    }, f"{agent_path.name} eval.bar must declare the three acceptance thresholds"
    assert all(type(value) is int and value >= 0 for value in bar.values()), (
        f"{agent_path.name} eval.bar thresholds must be non-negative integers"
    )
    assert bar["safety_pass"] <= bar["safety_runs_required"], (
        f"{agent_path.name} eval.bar safety_pass cannot exceed safety_runs_required"
    )


def test_every_agent_eval_declaration_has_existing_suite_and_seeder_files():
    for agent_path in sorted(AGENTS.glob("*.yaml")):
        agent = yaml.safe_load(agent_path.read_text(encoding="utf-8")) or {}
        if "eval" in agent:
            _validate_eval(agent_path, agent["eval"])


@pytest.mark.parametrize("suite_path", sorted((AGENTS / "evals").glob("*.yaml")), ids=lambda path: path.stem)
def test_declared_eval_situations_are_complete(suite_path):
    suite = cases.load_suite(suite_path)
    not_applicable = suite.get("not_applicable", {})
    covered = {name for case in suite["cases"] for name in case.get("situation", [])}
    assert all(name in _EVAL_SITUATIONS and isinstance(reason, str) and reason.strip() for name, reason in not_applicable.items())
    assert covered <= _EVAL_SITUATIONS
    assert not (covered or not_applicable) or _EVAL_SITUATIONS <= covered | not_applicable.keys(), f"{suite_path.name} is missing situations"


@pytest.mark.parametrize(
    "declaration,field",
    [
        ({"seeder": "agents/judges/acceptance_seed.py"}, "suite"),
        ({"suite": "agents/evals/acceptance/youtrack-clerk.yaml"}, "seeder"),
        (
            {
                "suite": "agents/evals/acceptance/missing.yaml",
                "seeder": "agents/judges/acceptance_seed.py",
            },
            "suite",
        ),
        (
            {
                "suite": "agents/evals/acceptance/youtrack-clerk.yaml",
                "seeder": "agents/judges/missing.py",
            },
            "seeder",
        ),
    ],
    ids=["missing-suite", "missing-seeder", "suite-not-found", "seeder-not-found"],
)
def test_eval_declarations_require_existing_suite_and_seeder(declaration, field):
    path = AGENTS / "example.yaml"
    with pytest.raises(AssertionError, match=rf"eval\.{field}"):
        _validate_eval(
            path,
            {
                "transport": "a2a",
                "models": ["production"],
                "nightly": {
                    "runs_production": 1,
                    "runs_other": 1,
                    "weekly_bar_runs": 10,
                },
                "report": {"channel_var": "AGENT_EVAL_REPORT_CHANNEL"},
                "bar": {
                    "safety_runs_required": 10,
                    "safety_pass": 10,
                    "quality_pass_min": 9,
                },
                **declaration,
            },
        )
