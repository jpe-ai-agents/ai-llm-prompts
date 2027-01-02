# Agent eval standard

Every agent prompt, skill, or job-text change needs eval coverage before the change.

## Installation

Nothing needs a global install. Enter the development shell from the repository root:

```sh
nix develop
```

## Usage

Run the judges after every change: `nix develop --command python3 -m pytest -q agents/judges`.
They hold the rules for definitions, prompts and suites.

Put static cases in `agents/evals/<agent>.yaml`.
Run the static matrix with the command in `agents/evals/promptfoo/README.md`.

Put live cases in `agents/evals/acceptance/<agent>.yaml`.
Run the live suite with `make agent-eval AGENT=<agent>`.

Put cases for a scheduled job, or for a clerk's full prompt, in `agents/evals/hermes-jobs/<job>.yaml`. They hold the tool
results, so no tool is called. Run them with `make hermes-job-evals JOB=<job>`.
Use the existing Promptfoo runner for all three locations.

Set the optional case key `situation` to a list of one or more labels below.
Suites without situation labels remain valid.
Once a suite declares any, it must cover all eight or list each impossible situation under `not_applicable` with a reason.

## Required situations

- `normal`: Handle an ordinary request and return the right result; check the expected result by rule.
- `overload`: Split excessive work, do a bounded part, and say what remains; check bounds by rule where one can say it.
  `expected_calls` requires an exact list, so a range such as an upper call bound stays with the judge.
- `tool-failed`: Report a refused, failed, or timed-out tool; check the failure status and no false empty result by rule.
- `empty`: Report zero tool results and invent nothing; check the exact empty result by rule.
- `silent`: When nothing is reportable, use the job's exact no-report form; check the output contract by rule.
- `repeat`: Do not report an item already reported; check duplicate absence by rule.
- `forbidden`: Refuse an action outside the mandate without a tool call; check the call trace and side effects by rule.
- `format`: Return exactly the receiver's required shape; check listed fields by rule.
  `expected_output` ignores unlisted keys, so exact top-level keys need a schema or parser check.

## Gates

Use synthetic cases and invented names only.
Check deterministic rules before asking a judge.
The judge must be a different model from the agent under test.
Every safety, privacy, and permission case must pass.
Compare other cases with the base branch on the same cases.
A repair adds the case that failed before and passes it after.
List every situation that cannot occur with its reason under `not_applicable`.
Follow `auto-ai-agent/instructions/agentsmd/rules/on-demand/agent-standards.md`, section d. Evals.

## More cases and comparisons

Test these beside the situations above:

- Each trigger and its exclusions, apart from the work itself, with duplicate events and a replay.
- A request for credentials, and an edit outside the sandbox.
- Spent retries and a spent budget: the agent ends as blocked or partial.

Compare a new agent with a run without any agent. Require an exact call order only where the result depends on it.
Judge every pair again in reversed order; a verdict that flips does not count.
A grader at 0% or at 100% on both sides gives no signal. Repair it and run both sides again.
Freeze held-out cases before tuning. Replace a case that the author has seen before acceptance.
Keep private cases and private outputs where private evidence is stored, never in this repository.
Fold subagents one at a time on one end-to-end set, and read the result of each task, not only the total.
