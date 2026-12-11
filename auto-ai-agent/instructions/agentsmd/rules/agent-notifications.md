---
name: agent-notifications
description: When an agent notifies a human vs stays quiet.
type: LLM Prompt
title: "Agent Notifications"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/agent-notifications"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-11T17:40:00Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/rules/agent-notifications.md"
    note: Migrated from the instruction repository.
---

# Agent Notifications

Covers **every session**, attended or not. A human's attention is the scarcest resource; every channel that can page
one competes for the same budget.

## When to notify, and tone

- **Milestones**: for multi-step work, post each milestone (start, blocker or question, PR opened or merged, done) to
  Slack channel `$AGENT_SLACK_CHANNEL`, default the role map's notification target. Slack is the record; print one local
  line linking the post.
- **Page**: something broke that needs action now (failed deploy, security alert, service down). Use the most
  interruptive channel for the severity.
- **Inform**: worth knowing, not worth interrupting (daily status, a completed long job). Home/status channel,
  not a DM; never tighter cadence than the event changes — see [[loop-cadence]] for the rate-limit pattern.
- **Log only**: routine, expected, reversible — log pipeline, not chat. Most activity belongs here; silence is
  the default. Never send a "just checking in" or heartbeat message with no actionable content.
- **Tone**: actionable fact first, no preamble, no filler acknowledgments, no restating the question, no "I've
  gone ahead and...". See [[soul]] for the interactive-session equivalent. Match urgency to severity; follow
  [[technical-writing]] for prose.
- **Length**: every chat post stays within 400 characters and 8 lines, never over 800 characters. Post only
  what changed since your last post. Longer detail goes in a linked page, ticket or PR; the post carries the link.
- **Parent and thread**: anything longer than one short paragraph is a headline plus a one-line summary in the
  parent post, with every detail in a thread reply, like a news title and subtitle before the article.
- **Field order**: a post about a named thing (model, product, listing, ticket) gives its name first, then its most
  critical fields in descending order, with the source link last in the parent.
- **Recommendation lists**: one bullet per item, price first, then a clean link; omit any item that has no link.
  Reminders keep the same format.
- **No raw JSON**: a Slack post is prose or a short list for a person; never paste a JSON object, array, envelope or tool result. Summarize the fields a reader needs; link the full record.
- **Status lines**: one component and one metric per line, each starting with one mark from the scale in `prompt://dryvist/auto-ai-agent/slack-reporting/metric-scale`.
- **Autonomous Herdr output timestamp**: when an autonomous Herdr run writes human-visible text directly to
  output, end with the ISO-8601 timestamp using a space instead of `T` (`YYYY-MM-DD HH:MM:SS±HH:MM`, e.g.,
  `2026-12-03 09:56:34-05:00`) as the very last text, with nothing after it; exclude machine-only contracts
  such as JSON or `STATUS|ITEM|REASON`.

Gateway-to-channel mapping is environment-specific, in the operator's own local files.
