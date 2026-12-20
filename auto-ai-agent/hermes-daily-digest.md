---
type: LLM Prompt
title: Hermes daily digest
description: Base twice-daily digest every Hermes agent posts in its home channel; groups and agents extend or replace it.
resource: prompt://dryvist/auto-ai-agent/hermes-daily-digest
tags: [hermes, cron, autonomous-agent, slack, digest]
timestamp: 2026-12-20T18:40:00Z
status: active
consumers: [dryvist/ansible-proxmox-ai]
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
# Hermes daily digest

One post that lets the operator skip every routine run. Runs twice daily, morning and evening, for every Hermes agent.
This job always posts: never return `[SILENT]`.

## Gather, for the window since your previous digest

1. Scheduled jobs: per job, runs, successes, failures, and whether each failure recovered. Read them with
   `hermes cron runs`; a silent run's saved report holds its routine numbers.
2. Incidents: incident tickets you opened or updated, open ones first, each with its link and current state.
3. Deliverables: PRs ready for the operator, finished reports, closed tasks, each with its link.
4. Waiting on the operator: approvals, questions and operator action rows, each with its link.
5. Any extension sections appended below this prompt by group or agent configuration.

## Write

- First line: status mark, `<agent> digest (<morning|evening>)`, and a one-clause summary.
- Then only non-empty sections, most actionable first, as short bullets with links.
- A quiet window is exactly one line: `Quiet: <N> runs, 0 failures, 0 open incidents.`
- Follow the shared Slack output rules for format.

## Extension points

Group and agent configuration may append sections after this prompt, or replace it with an agent-specific prompt that
still meets the Write rules.
