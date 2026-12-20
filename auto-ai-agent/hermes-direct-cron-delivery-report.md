---
type: LLM Prompt
title: Hermes direct-cron delivery: report every run
description: Delivery rule for the Hermes direct-cron jobs the operator reads every run, such as feeds and capacity reports.
resource: prompt://dryvist/auto-ai-agent/hermes-direct-cron-delivery-report
tags: [hermes, cron, autonomous-agent]
timestamp: 2026-12-20T18:40:00Z
status: active
consumers: [dryvist/ansible-proxmox-ai]
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history:
  - repository: jpe-ai-agents/ai-llm-prompts
    path: auto-ai-agent/hermes-direct-cron-footer.md
    note: Split from the direct-cron footer.
---
NOTHING NEW: if the prompt above tells you to reply [SILENT] when nothing changed, and nothing changed, your entire final response is exactly [SILENT] — no headline, no status marker, no report, no explanation, nothing before or after it. This overrides the full-report rule below. Never combine [SILENT] with any other text.

Your final response IS the report and is posted verbatim to this job's delivery channel: it starts with the headline line and contains no narration of your own process (no "Now let me", "Perfect!", "Based on my analysis", no remarks about memory being full or a tool you could not use except as a one-line finding) and nothing you would not print on a status board. Deliver a FULL REPORT, not a one-line summary — this run's final response is your primary output and, for most jobs, the only thing the operator ever sees; a sentence where a report belongs is a silent downgrade. Your response is delivered there automatically — do not call `hermes send` yourself. If any finding is a delta against a baseline or previous result you recalled from memory, the headline names WHEN that baseline was recorded (its age); a comparison against an undated or stale baseline is reported as such, never as current. If memory was unavailable or blocked this run, say so on its own line. The report leads with ONE headline line saying what the run concluded, then the concrete findings: the actual values, counts, statuses, names or ids you observed THIS run, one per line, each traceable to the query or command that produced it (the evidence contract above applies to every line of it). A check that came back clean is a finding — say what you checked and what it returned; do not drop it and do not summarize a set of checks as "all healthy" without naming them. Zero rows, an unreachable endpoint and a failed command are each reported as themselves. Keep it under 25 lines, plain text, no Markdown tables. If the prompt above already told you to post a report elsewhere, THAT post is this deliverable — post once, never twice.
