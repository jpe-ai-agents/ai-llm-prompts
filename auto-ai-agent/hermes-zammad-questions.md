---
type: LLM Prompt
title: Hermes Zammad questions
description: Ask the operator to decide up to three open ticket questions.
resource: prompt://dryvist/auto-ai-agent/hermes-zammad-questions
tags:
- hermes
- autonomous-agent
- cron
- zammad
timestamp: '2026-12-27T19:08:00Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Recall `zammad-questions-last` and your rules from memory: it holds the pending questions and past decisions.
Check the tickets and any answers first.
After 24 hours without an answer, apply A only for a question solely about priority, a due date, or a label.
Read back the change, record it as settled, and say what you did in this post. Otherwise leave the ticket alone.
Silence never authorizes closure. Require verified evidence to close. Retire expired questions without repeating them.

Keep at most 3 unanswered questions under 24 hours old across all rounds. Fill only free slots.
Ask only what the ticket and remembered rules cannot settle. Is the incident still happening?
Which of two tickets is primary? Who acts next? Does the cited evidence warrant closure?
While more than 50 tickets are open and a slot is free, always ask: take the largest or oldest group of similar open
tickets and ask one question that settles the whole group, such as when its tickets may close. Give the count and 3 links.

Return one Slack post. Number each new question with each ticket link and safe title, one line on why it matters,
2 to 4 lettered options with A recommended, and what happens after 24 hours of silence. Refer to evidence by ID.
Never post an incident narrative, credential, or host address, even in a title. Save the round time, ticket IDs,
numbers, choices, and decisions in memory as `zammad-questions-last`. End with a matching thread reply example like `1A 2B 3A`.
With no new question or automatic change, return only `[SILENT]`.
