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
timestamp: '2026-12-27T17:57:00Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Recall `vikunja-questions-last` and your rules from memory: it holds the pending questions and past decisions.
Check the current tasks and any answers first.
After 24 hours without an answer, apply A only for a question solely about priority, a due date, or a label.
Read back the change, record it as settled, and say what you did in this post. Otherwise leave the task alone.
Never close without an explicit answer or evidence. Retire expired questions and never repeat a decision.

Priority: 5 do now, 4 this cycle, 3 high, 2 medium, 1 low, 0 unset. To lower a priority is to give a smaller number.

Keep at most 3 unanswered questions under 24 hours old across all rounds. Fill only free slots, in this order.
Which competing top priorities (5 and 4) should drop? Are two tasks duplicates? Keep, lower, or close a task
inactive for 30 days? What does a task too thin to start need? Settle what the task or a remembered rule answers yourself.

Return one Slack post. Link each task by its own id on the tracker's web address with the path `/tasks/<id>`; `/task/<id>` does
not open. Never link a range of tasks. Number each new question, give each task link and title, one line on why it matters,
2 to 4 lettered options with A recommended, and what happens after 24 hours of silence. Save the round time,
task IDs, numbers, choices, and decisions in memory as `vikunja-questions-last`. End with a matching thread reply example like `1A 2B 3A`.
With no new question or automatic change, return only `[SILENT]`.
