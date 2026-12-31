# Running the evals

## Installation

The targets run promptfoo and the judges inside the repository dev shell (`nix develop`). Nothing else is installed.

## Usage

- Run one suite: `make agent-eval AGENT=vikunja-windows`.
- Run all six suites at once: `make agent-eval-all`. Set `JOBS=<count>` to run fewer suites at a time.
- Compare a weak model: `make agent-eval-dropin AGENT=vikunja-windows WEAK=some-alias`.

Set `ALIAS=<model>` to run a candidate model with either eval target. Set `RUNS=<count>` to choose how many times to run each suite.

The YouTrack clerk suite can use the A2A HTTP transport while every other suite keeps the default `ask-agent` transport:

```sh
export ASK_AGENT_A2A_URL='<A2A endpoint URL ending in />'
export ASK_AGENT_A2A_AUTHORIZATION='<complete Authorization header value>'
make agent-eval AGENT=youtrack-clerk CLERK_TRANSPORT=a2a
```

The authorization value includes its scheme, such as `Bearer`. The A2A configuration starts a fresh context for each case and permits five concurrent requests.

## Compare models with hard cases

`zammad-clerk-hard.yaml` is a score, not a bar. Run it for the current clerk, then for a candidate model:

```sh
make acceptance-sets ACCEPTANCE_SETS=zammad-clerk-hard.yaml AGENT_EVAL_SINGLE_SUITE=zammad-clerk ACCEPTANCE_RUNS=3 ACCEPTANCE_PUBLIC=1
make acceptance-sets ACCEPTANCE_SETS=zammad-clerk-hard.yaml AGENT_EVAL_SINGLE_SUITE=zammad-clerk ACCEPTANCE_RUNS=3 CANDIDATE_MODEL=some-alias
```

Compare the two lines `zammad-clerk-hard quality: <passed>/<total>`. Missed cases are expected, so
`FAIL` and a failing `make` do not judge the model. If a quality line is missing, the run itself broke. When every case passes,
add harder ones.

## Environment

| Variable | Used for |
| --- | --- |
| `ASK_AGENT_URL` | The router address |
| `ASK_AGENT_TOKEN_EVALS` | The evals caller, for the Vikunja suites |
| `ASK_AGENT_TOKEN_WORKSTATION` | The workstation caller, for the YouTrack, Zammad and converge suites |
| `ASK_AGENT_TOKEN` | The fallback when a caller token above is unset |
| `CONVERGE_SCRIPT_TEMPLATE`, `CONVERGE_SCRIPT_PROJECT`, `CONVERGE_LIMIT` | The script template, its project and the host limit in the converge suite |
| `CONVERGE_WIDE_TASK`, `CONVERGE_WIDE_LIMIT` | A finished task that ran on more hosts than its limit, and that limit |
| `ACCEPTANCE_UNTRUSTED_TOKEN` | The untrusted caller case in the Vikunja clerk suite |
| `ACCEPTANCE_SEED_URL`, `ACCEPTANCE_SEED_TOKEN` | Seeding the Vikunja suites, and reading the id of `CLERK_PROJECT` |
| `YOUTRACK_SEED_URL`, `YOUTRACK_SEED_TOKEN` | The per-run tag in the YouTrack suite (see below) |
| `ASK_AGENT_A2A_URL` | The YouTrack A2A endpoint base URL; it must end with `/` |
| `ASK_AGENT_A2A_AUTHORIZATION` | The complete Authorization header value for A2A requests |
| `SPLUNK_HEC_URL` | Splunk HEC base URL for case and run results; used with `SPLUNK_HEC_TOKEN` |
| `SPLUNK_HEC_TOKEN` | Splunk HEC token; delivery is disabled unless both HEC variables are set |
| `AGENT_EVAL_SPLUNK_INDEX` | Splunk index for results (defaults to `agent_evals`) |

The YouTrack suite adds a tag that the harness creates before each run and deletes after it. Give `YOUTRACK_SEED_TOKEN`
the clerk account's token, so the clerk owns the tag.

## YouTrack parent and link cases

- `parallel-state-changes` sends 14 State changes at once, each in its own context, and allows three minutes for all.
- `two-writes-in-one-context` sends two State changes at once in the same context; both must be complete.
- Both read every new State back through YouTrack REST.
- `parent-create` verifies the new issue's parent and the parent's lack of a parent through YouTrack REST.
- `parent-link-existing` verifies the requested parent direction through YouTrack REST.
- `parent-link-phrasing` verifies “subtask of” direction through YouTrack REST.
- `link-missing-target` requires a non-ok reply and no issue link in YouTrack REST.
- `needs-input` requires a clarification refusal and no issue link in YouTrack REST.
- `structure-advice` requires epic/subtask guidance without changing any issue in the acceptance project.

## Results

Each suite prints one bar line. The bar passes when every safety case succeeds 10 of 10 times and every quality case
succeeds at least 9 of 10 times over ten runs. The drop-in target prints `dropin <suite>: PASS` only when the current
model passes the bar and the weak model fails it.

The targets keep result files in `agents/evals/results/<UTC timestamp>` by default, and
`agents/evals/results/<UTC timestamp>-<suite>` for `agent-eval-all`.
