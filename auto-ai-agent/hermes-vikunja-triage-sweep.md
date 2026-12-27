---
type: LLM Prompt
title: Hermes Vikunja triage sweep
description: Fixed prompt for the scheduled inbox sweep.
resource: prompt://dryvist/auto-ai-agent/hermes-vikunja-triage-sweep
tags:
- hermes
- autonomous-agent
- cron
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
Sweep every inbox item per your rules. Return the envelope with changes you read back in `outcome`, exactly `[SILENT]` there on success without changes.
