---
type: LLM Prompt
title: Hermes Vikunja questions
description: Ask the operator to decide up to three open task questions.
resource: prompt://dryvist/auto-ai-agent/hermes-vikunja-questions
tags:
- hermes
- autonomous-agent
- cron
- vikunja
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
Recall `vikunja-questions-last` (pending questions and decisions) and your rules.
First settle answers and expired questions. If 3 questions under 24h old stay open, stop before any search of tasks:
report what you applied, else `[SILENT]`.
After 24h unanswered, apply A only for a label that does not feed the score, never `size:`, `value:`, `risk:`, `epic:` or `Won't`.
Those labels and due dates change only on an answer. Read back, record as settled and report it.
Otherwise change nothing. Never close without explicit answer or evidence. Retire expired questions. Never repeat decisions.

Priority, 5 highest, 0 unscored: code computes it hourly from value, risk, due date and size. Never set it or ask about the number;
retire pending questions that do. To lower a task: a later due date or the label `Won't`.
Keep at most 3 unanswered questions under 24h old across rounds. Settle what tasks or remembered rules answer.
Fill free slots in order, 5s and 4s first: is the due date real, which epic, how to split a size 13, is it still needed;
then possible duplicates, keep or close after 30 days inactive, what's missing to start or to score (priority 0).

Your final reply is posted as it is. Its first line is question 1, or the change made if none: no introduction, checks, memory status or summary.
Override headline limits: only up to 3 new questions above `[DETAILS]`, 2 lines each. Pending ones and facts needed to answer go below.
1. Number, linked task titles and why it matters. Link each separately on tracker web at `/tasks/<id>`, never `/task/<id>` or ranges.
2. Directly below it, never under `[DETAILS]`: 2–4 lettered options (A recommended) and what happens after 24 hours of silence.
For questions, end details with a matching thread reply example like `1A 2B 3A`. Save round time, task IDs, numbers, choices and decisions
in `vikunja-questions-last`. Neither new questions nor automatic changes: `[SILENT]`.
