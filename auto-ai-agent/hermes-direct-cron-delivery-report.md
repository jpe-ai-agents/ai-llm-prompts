---
type: LLM Prompt
title: "Hermes direct-cron delivery: report every run"
description: Delivery rule for the Hermes direct-cron jobs the operator reads every run, such as feeds and capacity reports.
resource: prompt://dryvist/auto-ai-agent/hermes-direct-cron-delivery-report
tags: [hermes, cron, autonomous-agent]
timestamp: "2026-12-27T19:15:00Z"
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
Automatic delivery every run unless the job specifies silence. For that case return only `[SILENT]`.
Never call `hermes send` or repeat a report delivered elsewhere.

For comparisons give baseline age up front. Flag missing, undated or stale baselines and unavailable history.
Cover each check, including clean results and exact counts. Distinguish zero results, unreachable sources and failed checks.
Keep the full evidence in the run record.
