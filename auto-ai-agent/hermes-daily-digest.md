---
type: LLM Prompt
title: Hermes daily digest
description: Base twice-daily digest every Hermes agent posts in its home channel; groups and agents extend or replace it.
resource: prompt://dryvist/auto-ai-agent/hermes-daily-digest
tags: [hermes, cron, autonomous-agent, slack, digest]
timestamp: "2026-12-31T14:36:20Z"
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
2. Incidents: ask `zammad-clerk` for at most 10 tickets updated since the previous digest, with title, state and `url`. List open tickets first.
3. Completed tasks: ask `vikunja-clerk` for at most 10 tasks done since the previous digest, with title and `url`. Add PRs
   ready for the operator and finished reports from their sources.
4. Linked approvals, questions and action rows waiting on the operator.
5. Group or agent extensions.

Read trackers only through those clerks over agent-to-agent, with exactly those two questions. Give both times in UTC. After an
error or no answer never ask again, in any wording: the clerk still works on the first question. Write `<clerk>: no answer
in time`, never that it is down, and go on. When an answer says `partial:`, say that more changed.
Copy each returned `url` verbatim. Never construct links.
Lead with status, agent, morning/evening and outcome. Summarize what opened, changed and closed by theme.
Detail nonempty groups, most actionable first.
Quiet window: `Quiet: <N> runs, 0 failures, 0 open incidents.`
Group or agent replacements follow the same delivery rules.
