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
Find stale Zammad incidents across all groups: state open, with no article and no state change in the last 48 hours. Add one nudge article to each stale ticket that names what is missing to resolve it, such as a probe result, a linked pull request or task, an owner, or a root cause. Skip any ticket that already has a nudge article from the last 24 hours, and skip any ticket recorded in memory key "zammad-ops-posted" within the last 24 hours. Post only when at least one ticket was nudged in this run. After posting, record each nudged ticket id and its time in "zammad-ops-posted". Lead the reply with the count, then one line per ticket: ticket link, hours since last update, what is missing. No tables. If no ticket is stale, post nothing.
