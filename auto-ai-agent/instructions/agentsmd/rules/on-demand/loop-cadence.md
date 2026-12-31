---
name: loop-cadence
description: Every heartbeat/recurring loop carries a minimum-interval gate backed by an idempotent marker file — a re-fired loop must no-op, never storm
type: LLM Prompt
title: "Loop Cadence"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/loop-cadence"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-25T12:10:00Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/rules/on-demand/loop-cadence.md"
    note: Migrated from the instruction repository.
---

# Loop Cadence

A session waits on events, not timers, and no model runs a heartbeat or an idle sweep of other sessions: see
`fleet-utilization.md`. The rules below are for the recurring loops that remain.

Every recurring loop, including watchdogs, self-wakeups and retry pollers, uses a durable
marker to enforce a minimum interval. Do not trust the scheduler to enforce it.

## Rules

- **Min-interval gate first.** The first action of every loop body is the
  cadence check; if the last completed run is newer than the minimum interval,
  exit without doing anything (including logging noise).
- **Idempotent marker, durable path.** Store the last-fire timestamp in a
  marker file on storage that survives the process (state dir, `$HOME`,
  ZFS-backed app home) — not in process memory, which a re-spawned loop loses.
- **Write the marker AFTER the work**, so a crashed run doesn't suppress the
  retry; a *storming* scheduler is gated, a *failed* run is not.
- **Pick the interval from the probed system,** not from zero: a poller may
  never fire faster than the watched state can change.

## Small batches

A job that calls a model takes few items per run. The wording that holds for every agent is the section "Small batches"
of [autonomous-base.md](https://github.com/jpe-ai-agents/ai-llm-prompts/blob/main/auto-ai-agent/autonomous-base.md).

## Start times

Nothing starts exactly on :00, :15, :30 or :45. With native skew, keep the nominal time: systemd `RandomizedDelaySec`
with `FixedRandomDelay=true`, or Splunk `allow_skew`. Without it (cron, Proxmox jobs, GitHub Actions), set an odd
minute. Keep the skew inside the job's window. Declare the schedule in the source of truth; add no scripts.

## Snippet (bash, reusable)

```bash
MARKER="$STATE_DIR/last-fire"            # durable, per-loop
MIN_INTERVAL=300                          # seconds — match the system's cadence
now=$(date +%s); last=$(cat "$MARKER" 2>/dev/null || echo 0)
(( now - last < MIN_INTERVAL )) && exit 0  # re-fire storms no-op here
# ... the actual loop body ...
printf '%s\n' "$now" > "$MARKER"           # only after the work succeeded
```

The same shape applies in any language: read marker → compare → work →
write marker. `exit 0` fits the one-tick-per-invocation shape (systemd/launchd
timers); inside a persistent in-process loop, `continue` past the body instead.

## Why

Schedulers double-fire, timers drift, supervisors restart, and an agent
re-entering its own loop is indistinguishable from a fresh tick. Without the
gate, each of those becomes N× the probes, N× the API calls, N× the alerts —
a self-inflicted outage. With it, the worst case is a no-op.
