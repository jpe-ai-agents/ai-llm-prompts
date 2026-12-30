---
type: LLM Prompt
title: "Brief delegates completely"
description: "What every delegate brief states: scope, runtime authority, checks, evidence, stops and difficulty."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/brief-delegates"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-30T23:20:00Z"
status: active
consumers:
  - dryvist/nix-ai
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: jpe-ai-agents/ai-llm-prompts
    path: "auto-ai-agent/claude-code/rules/brief-delegates.md"
    note: Moved from this file.
---
# Brief delegates completely

A subagent knows only its prompt: nothing of this conversation, the files you read,
the user's preferences or what already failed. What the brief leaves out, the delegate guesses or skips, and the
parent owns that outcome. A vague brief is the parent's failure, never the delegate's. Every brief states:

1. the goal and the intent behind it;
2. the exact scope (repo, absolute paths, branch or worktree), allowed paths, and what must not be touched;
3. constraints, patterns to follow (`file:line`) and decisions already made, pasted rather than referred to;
   for code, the native option to use first and a maximum of added lines, and that the work stops above it;
4. the success criterion: required checks, the expected result, and the narrowest additional proof justified by the change;
   Give the complete text of any file the delegate creates or tests, plus the command that runs it; a test
   described in prose costs a full job.
5. the output contract: final message one line or schema, with the evidence states below; report file only for write-capable delegates;
6. where to stop and report instead of guessing: missing authority, an unmet prerequisite, a gate, a refusal,
   ambiguous scope, or the named failure threshold (a second failure by default). A refusal or a missing prerequisite
   counts toward the threshold; the worker's own command mistake does not, it is corrected. Partial results are delivered.
   A brief for a publishing job names no local path, gives the exact commands for anything unusual, and covers at most
   about eight repositories. Whoever holds a signing key commits and pushes with `git`; only a worker without one commits
   through `gh api`. An existing request is brought up to date with `gh pr update-branch`, a conflict with a merge commit
   on its own branch, never by force. A sandbox coding job, always started through the delegation hook, ends with a
   checked patch that the caller publishes;
7. difficulty and risk in plain words, never a model name. Routing picks the cheapest tier the brief justifies, so
   a thin brief buys the weakest executor.

## Lines that every coding brief carries

Small models break these without being told, so paste them, and check each one in the diff before you keep a result:

- Look first for a check, helper or job that already does it, use it, and name what you found.
- Before you call code a defect, find out why it is so: its comment, its request, its measurement.
- Search and write only inside the given folder; start no background job and no second test run beside the first.
- Delete no file, entry or test outside the task, and never let a check compare less than before.
- A value that had to be set stays required: a missing one still fails and never becomes an empty text.
- Copy an existing value or expression from Git word for word; never retype it from memory.
- Invent no variable, option or path. A new one needs a default, a description and a caller.
- Keep the shape of input data and pass on every parameter that a call already passes.
- Keep each file under the repository's size limit; split it where the content divides.

## Runtime authority

State explicitly whether the delegate may edit, create files, access the network, contact internal services, install
dependencies, commit, push, or publish. Name permitted destinations and write paths. Enforce those boundaries through
the runtime's permissions, sandbox, and approval configuration; prose does not grant authority.

A folder that a delegate can reach counts as sent to it. Look at its content first. From a private repository give a
sparse checkout or a `git archive` export without inventory, host and group variables, or deployment documents.

For Codex, select `sandbox_mode` independently from `approval_policy`. Use `read-only` for research; use
`workspace-write` only for authorized write paths. Select `on-request` approvals for interactive work or `never`
for noninteractive work within its preauthorized scope. Replace unsupported `untrusted` approvals and migrate
deprecated `on-failure` according to the current configuration reference. Stop when the selected runtime cannot
enforce the brief's boundaries or required authority is missing.

## Verification and evidence

Supply the smallest relevant examples, tests, and references. Require whole-repository reading only when the task
needs it. Allow reasonable assumptions for routine choices within the stated scope. Run required checks and the
narrowest additional proof; broaden verification only for new failures, changes, or unresolved concerns.

Require the final output to identify, leaving out a line that has nothing to say, except failed or unrun checks:

- changed artifacts, with exact paths;
- checks passed, with commands and results;
- checks failed or not run, with commands and reasons;
- remaining blockers;
- delivery status: local changes, commits, push, draft PR, deployment, or external acceptance, as applicable.

Keep local validation, source generation, import, execution, and confirmed external receipt as separate evidence
states. Claim only the states verified in the run. Apply the agent and skill building standards
(`prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/agent-standards#e-coding-agent-briefs`) for
source attribution: A4, O1, O4, O5, O6, O7, D9, and F2.

## Brief check

Test: could a capable contractor with no access to this conversation finish from the brief alone? If not, rewrite
it. Never write "as discussed", "the bug we found", "look into X" or "based on your findings, implement it": handing
off understanding is not handing off work. Worked example: `prompt://dryvist/auto-ai-agent/model-delegation`.
