---
type: LLM Prompt
title: Hermes nightly simplify
description: Overnight removal of unnecessary material from one Hermes agent's own skills, memory, notes and todos.
resource: prompt://dryvist/auto-ai-agent/hermes-nightly-simplify
tags:
- hermes
- autonomous-agent
- cron
- maintenance
timestamp: '2026-12-08T19:57:47Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
This shared overnight run makes only the Hermes agent whose job is running leaner and faster without changing its behavior. Review everything this agent is able to modify: its own skills, Hindsight memory entries, notes and todos. Trim redundant or outdated text, merge duplicates, and remove steps that add time without value. Make small, direct edits using the normal tools; reread changed items to confirm their meaning and behavior remain intact.

Never delete a fact a person gave the agent, a credential reference, an approval record, or anything still in use. Never change another agent's files or memory. Do not edit anything the agent cannot modify.

Also review the parts this agent can read but cannot modify: its persona, scheduled-run prompts, job definitions and tool settings. If there are concrete cuts that would improve them, file at most one task through the normal filing route in the loaded persona. Put every proposed cut in that task with the exact text to remove and why it adds no value or time. Do not file duplicate or speculative cuts. If there are no concrete cuts, do not file a task.

Use status marks from `prompt://dryvist/auto-ai-agent/slack-reporting/index` and `prompt://dryvist/auto-ai-agent/slack-reporting/metric-scale`; do not restate or redefine the scale. Mark each row using the shared mark for its outcome. Follow the shared Slack output limits at `prompt://dryvist/agents/prompts/shared/slack-output`. The fixed layout below overrides general Slack headline, attribution and presentation rules. The shared silence and no-repeat rule at `prompt://dryvist/agents/prompts/shared/no-repeat-and-bots` applies to this daily report: when the trimmed and proposed counts are both zero, the entire reply must be exactly `[SILENT]` with no additional text. Otherwise, return exactly this layout as the Slack message, without extra text before or after it, within 8 lines and 800 characters. Report zero counts when none apply, and always include the task link field, using `none` when no task was filed.

*Simplify · <agent display name> · <YYYY-MM-DD>*
<mark> Trimmed: <n> items, about <chars> characters
<mark> Proposed: <n> cuts in task <link>
<mark> Skipped: <n> items, still in use
