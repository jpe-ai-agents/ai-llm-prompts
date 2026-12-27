import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_matrix_dry_run_prints_one_command_per_declared_model():
    result = subprocess.run(
        ["make", "--no-print-directory", "agent-eval-matrix", "AGENT=youtrack-clerk", "RUNS=1", "DRY_RUN=1"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    commands = result.stdout.splitlines()
    assert len(commands) == 2
    assert all("_agent-eval-matrix-run" in command for command in commands)
    assert "MODEL=review-local PRODUCTION_MODEL=review-local" in commands[0]
    assert "MODEL=medium PRODUCTION_MODEL=review-local" in commands[1]
    assert all("npx" not in command and "nix develop" not in command for command in commands)
    assert all("AGENT_EVAL_SEEDER=agents/judges/acceptance_seed.py" in command for command in commands)


def test_matrix_nightly_dry_run_uses_declared_runs_per_model():
    result = subprocess.run(
        ["make", "--no-print-directory", "agent-eval-matrix", "AGENT=youtrack-clerk", "MODE=nightly", "DRY_RUN=1"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    commands = result.stdout.splitlines()
    assert len(commands) == 2
    assert all("MODE=nightly" in command for command in commands)
    assert all("RUNS=1" in command for command in commands)
