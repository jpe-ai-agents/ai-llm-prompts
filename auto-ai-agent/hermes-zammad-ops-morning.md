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
Recall `zammad-ops-morning-last` first. Compare tickets in state new or open across all groups by ID, state, priority and assignee.
Post only for openings, closures, priority changes or reassignments since that summary. Before posting skip findings
in `zammad-ops-posted` from the last 24h. After posting save each posted finding and time there and current IDs and states to `zammad-ops-morning-last`.

Lead with open and changed counts. Group details by priority, highest first, oldest first within each.
Give linked titles, days since creation and owner or unassigned.
