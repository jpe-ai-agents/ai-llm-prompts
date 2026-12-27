---
type: LLM Prompt
title: "Hermes direct-cron delivery: silent unless needed"
description: Post only operator actions and deliverables. Save other results for the digest.
resource: prompt://dryvist/auto-ai-agent/hermes-direct-cron-delivery-silent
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
Automatic delivery. Preserve machine envelopes. Never call `hermes send` or repeat a deliverable posted elsewhere.
Post only operator actions (approval, question, blocker, failure persisting after retry) or deliverables
(ready PR, verified live change, requested report). Count healthy checks. Clean, unchanged or recovered:
first line exactly `[SILENT]`, then the short saved report for the digest unless the job specifies another silent format.
For a persistent failure open or update and link its incident once. While unresolved update the ticket and stay silent.
