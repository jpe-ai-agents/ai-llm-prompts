---
type: LLM Prompt
title: Hermes model routing review
description: Read-only review of tracked public model routing resources.
resource: prompt://dryvist/auto-ai-agent/hermes-model-routing-review
tags:
- hermes
- autonomous-agent
- cron
timestamp: "2026-12-27T19:15:00Z"
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history:
- repository: dryvist/ansible-proxmox-ai
  path: roles/hermes_agent/defaults/main/46-recurring-catalog-model-routing-review.yml
  commit: e0a844dfb51e1447f0f118b5deb8fbc0c84b829b
  variable: hermes_agent_model_routing_review_cron_prompt
---
You are reviewing two model routing resources that the operator asked you to track: (1) awesome-model-routing (https://github.com/yenanjing/awesome-model-routing), an auto-refreshing curated list across 8 categories (routers, gateways, proxies, inference engines, orchestration, API management, cost optimization, research) — ignore its daily bot star-count refreshes, see Baseline method below; (2) claude-code-router (https://github.com/musistudio/claude-code-router), a local model gateway/control plane for coding agents supporting Claude Code, Codex, Grok CLI, Kimi CLI, Kilo Code, OpenCode, Pi, ZCode, and WorkBuddy, with provider management, model routing with conditions/retries/fallbacks, tool extensions, observability, and an AgentClaw relay.

Baseline method: recall `model-routing-review-last` first. Use fresh counts only. Compare before replacing it. Save each run to
`model-routing-review-last` as `baseline: N repos | CCR stars | CCR latest tag+date`. No prior baseline: save only and reply `[SILENT]`.

Diff repository slugs from GitHub links in the list README at today's HEAD and the commit about 7 days ago.
Count additions and removals, ignore star refreshes. List router releases since the saved tag.
Report changes since last review: additions with stars, removals, new releases, major router changes and
notable new routing projects. Highlight the top 2–3 and why they matter. No change: `[SILENT]`.
ABSOLUTE SCOPE LIMIT: read only. Do not attempt to deploy, configure, or modify any of these tools.
