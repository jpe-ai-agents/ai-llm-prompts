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
timestamp: "2026-12-28T00:30:00Z"
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Recall `vikunja-questions-last` (pending questions and decisions) and your rules. Check tasks and answers first.
After 24h unanswered, apply A only for a due date or label alone, never `Won't`. Read back, record as settled and report it.
Otherwise change nothing. Never close without explicit answer or evidence. Retire expired questions. Never repeat decisions.

Priority, 5 highest, 0 unscored: code computes it hourly, never set it. To lower a task: a later due date or the label `Won't`.
Keep at most 3 unanswered questions under 24h old across rounds. Settle what tasks or remembered rules answer.
Fill free slots in order: which competing 5s or 4s to lower, possible duplicates, keep/lower/close after 30 days
inactive, what's missing to start or to score (priority 0).

Override headline limits: up to 3 new questions above `[DETAILS]`, 2 lines each.
1. Number, linked task titles and why it matters. Link each separately on tracker web at `/tasks/<id>`, never `/task/<id>` or ranges.
2. 2–4 lettered options (A recommended) and what happens after 24 hours of silence.
For questions, end details with a matching thread reply example like `1A 2B 3A`. Save round time, task IDs, numbers, choices and decisions
in `vikunja-questions-last`. Neither new questions nor automatic changes: `[SILENT]`.
