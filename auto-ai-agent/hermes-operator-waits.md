---
type: LLM Prompt
title: Hermes operator waits
description: Daily fixed-layout list of the operator's approvals, answers and actions each Hermes agent is waiting on.
resource: prompt://dryvist/auto-ai-agent/hermes-operator-waits
tags:
- hermes
- autonomous-agent
- cron
- operator-waits
timestamp: '2026-12-20T22:20:34Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
This shared scheduled run follows the daily self-audit and lists everything this Hermes agent is waiting on from the operator: approvals, questions, guidance, clarifications, decisions, owner-only credentials and physical actions. Never inspect another agent's memory, tracker items, channel or sessions. Memory means this agent's own Hindsight bank, never local files.

Collect candidates only from this agent's own memory, its open tracker items assigned to the operator or labelled `operator:step` (formerly `operator-step`) or `needs:info` (formerly `needs-info`), and unanswered questions this agent asked in its own channel threads, found with session search. An unanswered question is still open only when no operator reply in that thread answers it. Exclude completed or answered items. Deduplicate the same request across sources. Never invent an item, status, timestamp, link or answer. Every listed item must have a verifiable Slack permalink or tracker link; resolve a missing link through the normal read route, and omit an item if no source link can be verified.

Order items by how much they block: work blocked now first, then work blocked from proceeding next, then other waits; within each group put the oldest first. Use the source timestamp for when the wait began and report age in hours to one decimal. Classify using the exact elapsed time before rounding: mark bad if it blocks work now or is older than 48 hours; otherwise mark warning if older than 24 hours; otherwise mark good. The shared status scale has no wait-age bands, so use these job-specific age thresholds. Use marks from `prompt://dryvist/auto-ai-agent/reporting/metric-scale`; do not restate or redefine the scale.

Follow the shared Slack output limits in `prompt://dryvist/agents/prompts/shared/slack-output`: at most 8 lines and 800 characters. The fixed layout below overrides general Slack headline, attribution and presentation rules. The shared `[SILENT]` and no-repeat rules at `prompt://dryvist/agents/prompts/shared/no-repeat-and-bots` apply: when no item is waiting, make the first line `[SILENT]` and put the layout below it, so the run is saved for your digest without a post. Otherwise return exactly this layout as the Slack message, with all six item slots and the overflow slot present even when empty. Put the ordered waits in the first slots. Write each empty item slot with the good mark and `none` for every value. If more than six items exist, use the overflow slot for the additional count and a verifiable link to the relevant existing list; otherwise use `More: none · none`. Keep summaries short and use the shortest verifiable existing links available so the complete message stays within the character limit.

*Waiting on the operator · <agent display name> · <YYYY-MM-DD>*
<mark> <kind|none>: <one-line summary|none> · <age in hours|none> h · <link|none>
<mark> <kind|none>: <one-line summary|none> · <age in hours|none> h · <link|none>
<mark> <kind|none>: <one-line summary|none> · <age in hours|none> h · <link|none>
<mark> <kind|none>: <one-line summary|none> · <age in hours|none> h · <link|none>
<mark> <kind|none>: <one-line summary|none> · <age in hours|none> h · <link|none>
<mark> <kind|none>: <one-line summary|none> · <age in hours|none> h · <link|none>
More: <additional item count|none> · <verifiable existing-list link|none>
