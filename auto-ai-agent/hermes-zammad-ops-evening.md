---
type: LLM Prompt
title: Hermes Zammad ops evening
description: Evening incident review of Zammad tickets created or closed today, with closure evidence.
resource: prompt://dryvist/auto-ai-agent/hermes-zammad-ops-evening
tags:
- hermes
- autonomous-agent
- cron
- zammad
timestamp: '2026-12-08T12:00:00Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Review Zammad incidents created or closed today across all groups, using the scheduler's run date as today. For each ticket closed today, read its closing article and state the resolution evidence it cites: a probe result, a merged pull request link, or a done linked task. A closed ticket whose closing article cites none of these is flagged NO EVIDENCE. List each ticket created today with its current state. Post only when something changed since the last run: a ticket created or closed today, or a ticket flagged NO EVIDENCE. Before posting, read memory key "zammad-ops-posted" and skip any finding recorded there within the last 24 hours. After posting, record each posted finding and its time in "zammad-ops-posted". Lead the reply with the counts: created=<n> closed=<n> closed_without_evidence=<n>. Then one line per ticket. If nothing changed, post nothing.
