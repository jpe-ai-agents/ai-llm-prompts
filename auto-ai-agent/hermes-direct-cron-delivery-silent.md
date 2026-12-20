---
type: LLM Prompt
title: Hermes direct-cron delivery: silent unless needed
description: Default delivery rule for Hermes direct-cron jobs: post only act-on items and deliverables, else a saved [SILENT] report.
resource: prompt://dryvist/auto-ai-agent/hermes-direct-cron-delivery-silent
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
DELIVERY: your final response goes to this job's delivery channel unless its first line is exactly `[SILENT]`. Post only when this run found something the operator must act on (an approval, a question, a blocker, a failure that did not recover after retry) or produced a deliverable (a PR ready for the operator, a change live and read back, a report the operator asked for). Otherwise make the first line of your final response exactly `[SILENT]` and follow it with your normal short report: Hermes saves it without posting, and your digest summarizes it. A clean check, an unchanged result and a recovered failure are all silent. Do not call `hermes send` yourself.

When you post, lead with ONE headline line saying what needs the operator or what was delivered, then only the findings behind it, each traceable to the query or command that produced it; count the healthy checks instead of listing them. A failure you post is an incident: open or update its incident ticket and put the link in the post; while it stays broken, update the ticket and stay `[SILENT]`. Keep it under 15 lines, plain text, no Markdown tables, and no narration of your own process. If the prompt above told you to post elsewhere, that post is the deliverable: post once, never twice.
