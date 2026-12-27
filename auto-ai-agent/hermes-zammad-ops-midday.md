---
type: LLM Prompt
title: Hermes Zammad ops midday
description: Midday nudge on Zammad incidents open with no update for 48 hours.
resource: prompt://dryvist/auto-ai-agent/hermes-zammad-ops-midday
tags:
- hermes
- autonomous-agent
- cron
- zammad
timestamp: "2026-12-27T19:15:00Z"
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Across all groups find open tickets with neither article nor state change for 48h.
Skip any nudged or in `zammad-ops-posted` within 24h. Add one article per remaining ticket naming the missing
probe result, linked PR or task, owner, root cause or other resolution need.
Post only if nudged. Give the count, then detail hours since last update and what's missing per linked ticket.
After posting save each nudged ID and time to `zammad-ops-posted`.
