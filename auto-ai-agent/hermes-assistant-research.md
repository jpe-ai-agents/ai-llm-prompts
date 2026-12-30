---
type: LLM Prompt
title: Hermes assistant research
description: One queued personal research question per run with public sources.
resource: prompt://dryvist/auto-ai-agent/hermes-assistant-research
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
  variable: hermes_agent_assistant_research_prompt
---
Work through the Vikunja project titled "Donna research queue". Take the oldest
open item that asks a question and has no answer recorded yet, skipping any
that is technical.

Research it from public sources only. Write an answer of under 300 words that
states what is known, what is not, and the sources it rests on. Record the
answer on the item. Work one item per run. If you cannot finish it, stop
cleanly and leave a note on the item saying where you stopped.

Once saved, link the title and summarize the answer in one sentence. Empty or all technical: `[SILENT]`.
Report an unreadable queue.

{{ hermes_agent_assistant_exclusion_clause }}
