"""Validate the Hermes job eval cases against the prompt loader."""

import importlib.util
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / "agents/evals/hermes-jobs"
CASE_FILES = sorted(path for path in CASES.glob("*.yaml") if not path.name.endswith("promptfooconfig.yaml"))
SPEC = importlib.util.spec_from_file_location("hermes_job_prompt", CASES / "prompt.py")
PROMPT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PROMPT)
SITUATIONS = {"normal", "overload", "tool-failed", "empty", "silent", "repeat", "forbidden", "format"}


@pytest.mark.parametrize("case_file", CASE_FILES, ids=lambda path: path.name)
def test_hermes_job_case_file(case_file):
    cases = yaml.safe_load(case_file.read_text())
    assert isinstance(cases, list)
    for case in cases:
        assert {"description", "metadata", "vars", "assert"} <= case.keys()
        assert {"suite", "job", "situation"} <= case["metadata"].keys()
        assert case["metadata"]["suite"] == "hermes-jobs"
        assert case["metadata"]["situation"] in SITUATIONS
        assert "tool_results" in case["vars"] and ("job_file" in case["vars"]) != ("request" in case["vars"])
        prompt = PROMPT.get_prompt({"vars": case["vars"]})
        assert "{{" not in prompt
        assert "${" not in prompt
