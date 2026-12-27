"""Checks of the agent abilities that the runner tests in Slack."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLACK = ROOT / "agents/evals/slack"


def test_provider_and_assertions():
    subprocess.run(["node", "--test", *sorted(map(str, SLACK.glob("*.test.cjs")))], check=True, timeout=60)


def test_weekly_run_repeats_every_case_three_times():
    command = ["make", "-n", "agent-eval-slack", "AGENT=example", "MODE=weekly"]
    recipe = subprocess.run(command, check=True, cwd=ROOT, timeout=60, capture_output=True, text=True).stdout
    assert "for run in $(seq 1 3); do" in recipe
    assert '--mode "weekly" --runs-expected "3"' in recipe
