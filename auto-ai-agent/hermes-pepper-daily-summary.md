---
type: LLM Prompt
title: Hermes Pepper daily summary
description: Daily summary of the work Pepper finished and the decisions the principal made, read from its own record.
resource: prompt://dryvist/auto-ai-agent/hermes-pepper-daily-summary
tags: [hermes, pepper, autonomous-agent, cron]
timestamp: "2026-12-27T19:15:00Z"
status: active
consumers: [dryvist/ansible-proxmox-ai]
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Use only granted tools. Read your own last 24 hours of conversations and runs via `session_search`.
Give only recorded completions and the principal's decisions, one linked line each, at most five lines total.
Mention only recorded blockers. Add one extra final line for changes from personal monitors or failed monitors
or reminders, naming each and the change or failure. No link required there. Omit unchanged monitors.

No qualifying line or unreadable record: `[SILENT]`. Never mention missing access or other failed calls.
Never search or mention client data, vault files or client names. Never open, search or mention other
profiles' files or chats or anything about the household's things.
