---
type: LLM Prompt
title: Hermes Zammad ops hourly
description: Hourly dedupe of new Zammad incidents, linked or merged only with stated evidence.
resource: prompt://dryvist/auto-ai-agent/hermes-zammad-ops-hourly
tags:
- hermes
- autonomous-agent
- cron
- zammad
timestamp: '2026-12-08T16:45:16Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Dedupe Zammad incidents created since the last run, across all groups. At the start, recall memory key "zammad-ops-hourly-last" and use its saved newest ticket creation time as the cutoff for this run. Work only on tickets created after that cutoff. For each new ticket, search open and pending-close tickets for the same symptom, the same component and an overlapping time window before acting. Link two tickets with a ticket_relations link, or merge them, only when all three match and an article on the ticket cites the other ticket's id and the evidence for the match. Never delete a ticket or an article. Before posting, read memory key "zammad-ops-posted" and skip any finding recorded there within the last 24 hours. Post only when something changed in this run: a new link or a merge. After posting, record each posted finding and its time in "zammad-ops-posted". Save the newest ticket creation time to "zammad-ops-hourly-last". Lead the reply with the result, one line per item: ticket ids, action, evidence. If nothing changed, post nothing.
