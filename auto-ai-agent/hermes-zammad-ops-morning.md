---
type: LLM Prompt
title: Hermes Zammad ops morning
description: Morning summary of open Zammad incidents by priority and age, oldest first.
resource: prompt://dryvist/auto-ai-agent/hermes-zammad-ops-morning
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
Summarize open Zammad incidents for the morning across all groups: tickets in state new or open. Group by priority, highest first; within each priority, list oldest first. One line per ticket: ticket link, priority, age in days since creation, owner (assignee, or unassigned), and title. At the start, recall memory key "zammad-ops-morning-last" and compare its saved ticket IDs and states with the current IDs and states. Post only when something changed since the last summary: a ticket opened, closed, re-prioritized or reassigned. Before posting, read memory key "zammad-ops-posted" and skip any finding recorded there within the last 24 hours. After posting, record each posted finding and its time in "zammad-ops-posted", and save the current ids and states to "zammad-ops-morning-last". Lead the reply with the open count and the change count, then one line per ticket. No tables. If nothing changed, post nothing.
