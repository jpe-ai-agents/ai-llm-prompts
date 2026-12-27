---
type: LLM Prompt
title: Hermes Vikunja windows sweep
description: Fixed prompt for the scheduled maintenance-window sweep.
resource: prompt://dryvist/auto-ai-agent/hermes-vikunja-windows-sweep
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
Close each lapsed maintenance window. Return only your six-key JSON envelope.
Summarize changes you read back in `outcome`. On success without changes set it to exactly `[SILENT]`.
