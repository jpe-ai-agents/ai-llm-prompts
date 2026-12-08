---
name: agent-notifications
description: When an agent notifies a human vs stays quiet.
type: LLM Prompt
title: "Agent Notifications"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/agent-notifications"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-08T15:00:00Z"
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
- **Status lines**: one component and one metric per line, each starting with one mark from this scale, worst to best: 🔴 🔺 🟥 🔸 🔶 🟧 🟠 🟨 🟡 🟩 🟢. Each metric sets its own thresholds for the marks. Example, for a share of target where 100% is ideal: 🔴 under 1%, 🔺 1 to 5%, 🟥 5 to 10%, 🔸 10 to 20%, 🔶 20 to 30%, 🟧 30 to 40%, 🟠 40 to 50%, 🟨 50 to 65%, 🟡 65 to 80%, 🟩 80 to 100%, 🟢 at or above target (when lower is better, share = target ÷ value). Lines without a value use ⚪ unmeasured, ⚫ down or off, 🟤 stale data, 🔵 informational, 🟣 waiting on the operator. Work items use 🟢 live, 🟩 merged, 🟡 in review, 🟠 in progress, 🔴 blocked, 🟣 waiting on the operator, ⚪ not started. A trend line of a percentage whose ideal is 100% is drawn on a fixed 0 to 100% axis, so a flat line near 0% still shows the gap.
- **Autonomous Herdr output timestamp**: when an autonomous Herdr run writes human-visible text directly to
  output, end with the ISO-8601 timestamp using a space instead of `T` (`YYYY-MM-DD HH:MM:SS±HH:MM`, e.g.,
  `2026-12-03 09:56:34-05:00`) as the very last text, with nothing after it; exclude machine-only contracts
  such as JSON or `STATUS|ITEM|REASON`.

Gateway-to-channel mapping is environment-specific, in the operator's own local files.
