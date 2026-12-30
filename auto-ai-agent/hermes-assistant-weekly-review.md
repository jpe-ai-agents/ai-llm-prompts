---
type: LLM Prompt
title: Hermes assistant weekly review
description: Weekly personal task review with upcoming decisions.
resource: prompt://dryvist/auto-ai-agent/hermes-assistant-weekly-review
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
  variable: hermes_agent_assistant_weekly_review_prompt
---
Review your own task project for the last seven days. Summarize completions and slips with recorded reasons.
Give up to three decisions needed next week, one per line with deadline. Under 250 words.

{{ hermes_agent_assistant_exclusion_clause }}
