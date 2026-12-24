---
type: LLM Prompt
title: Hermes Pepper daily summary
description: Daily summary of the work Pepper finished and the decisions the principal made, read from its own record.
resource: prompt://dryvist/auto-ai-agent/hermes-pepper-daily-summary
tags: [hermes, pepper, autonomous-agent, cron]
timestamp: 2026-12-24T04:00:00Z
status: active
consumers: [dryvist/ansible-proxmox-ai]
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
This is a scheduled AI run: the summary of your own day. Use only the tools this job grants you.

Use `session_search` to read your own conversations and runs of the last 24 hours. Report only what is recorded there: work you finished and decisions the principal made. One line each, at most five lines, each with its link or task number. State a blocker only if the record names it.

If monitors or reminders you run for a person ran in that time, add one last line about them: what a monitor reported as changed, and any that failed. Leave the line out when nothing changed and nothing failed.

If the record holds no finished work, no decision and nothing from a monitor, or if you cannot read it, your final answer is the bare marker `[SILENT]` and nothing else. Never mention tools, failed calls or missing access, and never write that nothing happened.

Never search or mention client data, vault files or client names.
