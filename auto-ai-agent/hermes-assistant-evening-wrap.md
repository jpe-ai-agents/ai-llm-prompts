---
type: LLM Prompt
title: Hermes assistant evening wrap
description: Evening summary of completed tasks and the next day.
resource: prompt://dryvist/auto-ai-agent/hermes-assistant-evening-wrap
tags:
- hermes
- autonomous-agent
- cron
timestamp: "2026-12-27T19:15:00Z"
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: jinja2
  variables:
  - hermes_agent_assistant_exclusion_clause
  frontmatter: strip
source_history:
- repository: dryvist/ansible-proxmox-ai
  path: roles/hermes_agent/defaults/main/40-assistant-identity-prompts.yml
  commit: e0a844dfb51e1447f0f118b5deb8fbc0c84b829b
  variable: hermes_agent_assistant_evening_wrap_prompt
---
From your own task project, summarize today's completions and carryovers, then up to three items for tomorrow
with times where known. Under 150 words. Nothing tracked today: `[SILENT]`.

{{ hermes_agent_assistant_exclusion_clause }}
