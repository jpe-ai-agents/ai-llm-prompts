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
timestamp: "2026-12-28T02:20:00Z"
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Recall `zammad-questions-last` (pending questions and decisions) and your rules.
First settle answers and expired questions. If 3 questions under 24h old stay open, stop before any search of tickets:
report what you applied, else `[SILENT]`.
After 24h unanswered, apply A only for priority, due date or label alone. Read back, record as settled and report it.
Otherwise change nothing. Silence never permits closure. Require verified evidence to close. Retire expired questions without repeats.

Keep at most 3 unanswered questions under 24h old across rounds. Fill free slots only where tickets and rules cannot settle
whether the incident persists, which ticket is primary, who acts next or whether evidence warrants closure. Above 50 open with a free slot, always ask one question
settling the largest or oldest similar group. Give count and 3 links.

Your final reply is posted as it is. Its first line is question 1, or the change made if none: no introduction, checks, memory status or summary.
Override headline limits: only up to 3 new questions above `[DETAILS]`, 2 lines each. Pending ones and facts needed to answer go below.
1. Number, safe linked ticket titles and why it matters.
2. Directly below it, never under `[DETAILS]`: 2–4 lettered options (A recommended) and what happens after 24 hours of silence.
Use evidence IDs only in links. Never post incident narratives, credentials or host addresses, even in titles.
For questions, end details with a matching thread reply example like `1A 2B 3A`. Save round time, ticket IDs, numbers, choices and decisions
in `zammad-questions-last`. Neither new questions nor automatic changes: `[SILENT]`.
