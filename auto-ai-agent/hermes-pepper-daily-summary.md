---
type: LLM Prompt
title: Hermes Pepper daily summary
description: Daily summary of the work Pepper finished and the decisions the principal made, read from its own record.
resource: prompt://dryvist/auto-ai-agent/hermes-pepper-daily-summary
tags: [hermes, pepper, autonomous-agent, cron]
timestamp: 2026-12-23T00:00:00Z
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

If the record holds neither finished work nor a decision, or if you cannot read it, your final answer is the bare marker `[SILENT]` and nothing else. Never mention tools, failed calls or missing access, and never write that nothing happened.

Never search or mention client data, vault files or client names.

Never open, search or mention the files and chats of your other profiles, or anything about the household's things.
