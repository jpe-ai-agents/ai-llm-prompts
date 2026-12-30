---
type: LLM Prompt
title: Hermes daily digest
description: Base twice-daily digest every Hermes agent posts in its home channel; groups and agents extend or replace it.
resource: prompt://dryvist/auto-ai-agent/hermes-daily-digest
tags: [hermes, cron, autonomous-agent, slack, digest]
timestamp: "2026-12-27T19:15:00Z"
status: active
consumers: [dryvist/ansible-proxmox-ai]
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Always post the morning and evening home digest, even when quiet. Since the previous digest gather:

1. Per job, runs, successes, failures and recoveries from `hermes cron runs`, including saved silent reports.
2. Incidents you opened or updated and their states, open first, from `zammad-clerk`.
3. Completed tasks from `vikunja-clerk`, plus PRs ready for the operator and finished reports from their sources.
4. Linked approvals, questions and action rows waiting on the operator.
5. Group or agent extensions.

Read trackers only through those clerks over agent-to-agent. Copy each returned `url` verbatim. Never construct links.
Lead with status, agent, morning/evening and outcome. Summarize what opened, changed and closed by theme.
Detail nonempty groups, most actionable first.
Quiet window: `Quiet: <N> runs, 0 failures, 0 open incidents.`
Group or agent replacements follow the same delivery rules.
