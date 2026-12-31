---
name: subagent-resilience
description: Subagent fan-outs need a health probe first and a solo fallback — the orchestration substrate is allowed to fail without killing the mission
type: LLM Prompt
title: "Subagent Resilience"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/subagent-resilience"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-10-18T08:44:13-04:00"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/rules/on-demand/subagent-resilience.md"
    note: Migrated from the instruction repository.
---

# Subagent Resilience

The subagent/spawn substrate (tmux panes, agent supervisors, `fork()` itself)
can fail. Plans that require subagents need a solo fallback.

## Rules

- **Probe before fan-out.** Spawn one trivial probe and confirm that it returns
  real output within 10 seconds before dispatching a batch. This finds a dead or phantom substrate
  before the batch loses work.
- **Parallelize ready work.** Launch all independent, ready tasks in parallel;
  sequence only for real dependencies or same-file conflicts.
- **Verify liveness, not just launch.** A spawn that returns an id is not a
  working agent. Treat "no output within a sane deadline" as a
  failed spawn and retry once — then fall back.
- **Solo fallback is mandatory.** Every plan built on delegation must state
  what runs single-threaded when spawning is unavailable. The mission
  degrades to serial execution — it does not abort, and it does not restart
  shared infrastructure (e.g. the tmux server) that would kill the session
  itself mid-run.
- **Don't self-amplify.** When spawns fail, do not retry-loop new spawns on a
  timer; probe occasionally (with backoff), work solo meanwhile.

## No silent job

- Every dispatch sets the tool's own timeout.
- One monitor per background job. It fires on exit or after 15 minutes with no new output or commit.
- On a breach: read the last output once, stop the job, log the failure case, then re-dispatch one rung up or
  split the task. After two re-dispatches, park it as a tracked task.
- A stuck job is also a defect. Its failure class goes on the fix list of the tool that let it hang.

## The artifact clock

A live agent producing nothing is a worse failure than a dead one: it looks
healthy, so the lead keeps waiting. **Silence is no signal, never progress.**

- **Push within 30 minutes, even unfinished.** State it in every brief. A
  branch on the remote is the only proof work exists — unpushed work is
  invisible to every PR-based check and indistinguishable from no work.
- **Verify by artifact, never by asking.** Before sending a status message,
  run the checks. They take seconds and return ground truth; a status reply
  is at best a claim:

  ```bash
  gh pr list -R <owner>/<repo> --state open
  git -C <worktree> rev-list --count origin/<base>..HEAD
  git -C <worktree> status --porcelain | wc -l
  ```

- **The lead lands the last mile.** If the next check finds unpushed work on
  disk, the lead commits and pushes it without asking. Merging a green PR,
  running one diagnostic command, or rescuing an at-risk worktree are lead
  actions. Delegate large or context-heavy work, never small blockers.
- **Serialise the critical path.** Parallel agents against one gate waste
  slots. The blocking item gets the first slot and the lead's attention, not
  equal footing with cosmetic work.
- **A push is not done until the remote says so.** Read the remote back before
  reporting a push complete — `git ls-remote origin <branch>` or the PR's
  `headRefOid`. A local success message does not prove the remote has the
  intended state: a detached HEAD, a stale base and a push to the wrong ref all
  report success. In doubt between closing and merging a request, close it:
  only that can be undone.
- **When two instructions conflict, verify, then take the reversible side.**
  Messages can be stale. Check what the remote contains, then choose the step
  that can be undone. Closing a PR is reversible; merging one that deletes
  work is not.

## Why

A probe and a declared fallback turn a failed fan-out into serial work that
still delivers.

## How to apply

At plan time, write the fan-out as: probe → bounded batches → per-agent
liveness deadline → documented solo path. Cross-ref: `tool-use.md`
(Delegation contract), the agentops `orchestrate` skill
(`/agentops:orchestrate`) for dispatch, `model-delegation.md` for tiering.
