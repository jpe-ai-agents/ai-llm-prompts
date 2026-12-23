---
name: agent-notifications
description: When an agent notifies the operator vs stays quiet.
type: LLM Prompt
title: "Agent Notifications"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/agent-notifications"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-20T18:40:00Z"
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

Covers **every session**, attended or not. The operator's attention is the scarcest resource; every channel that can page
one competes for the same budget.

## When to notify, and tone

- **What reaches Slack**: only (a) items the operator must act on: an approval, a question, a blocker, or a failure
  that did not recover; and (b) real deliverables: a PR ready for the operator, a change merged and read back live,
  or a report the operator asked for. Routine success and no-op runs never post; "started" and "PR opened" are not
  posts. The goal is that the operator reads every message. Post to `$AGENT_SLACK_CHANNEL`, default the role map's
  notification target, and print one local line linking the post. Send with `openbao-slack-creds send <channel>
  <text>` inside the existing Doppler credential wrapper so the bot is the sender; use Slack MCP only to read,
  search, and manage lists, never to send messages.
- **Failures**: a failure that recovers by retry or self-heal stays silent. One that does not is an incident
  ([[incident-management]]): post it once, never again while it stays broken, then post one "resolved" line when
  it clears. Both posts link the incident ticket.
- **Page**: a critical alert (for example, a failed deploy, security alert, or service down) needs immediate action
  by an agent or the operator because, without it, the homelab stays degraded in a way that impacts development or
  other agents; anything else is at most an alert, posted once per issue as in **Failures**. Use the
  most interruptive channel for the severity.
- **Alert channels**: alert and critical-alert channels carry only posts rendered by the shared alert hub, so every
  post in a channel has one format. Senders publish structured fields to the hub and never post to those channels
  directly. There is exactly one critical-alert channel, named in the channel map, and every source's critical
  alerts land there.
- **Log only**: everything else goes to the log pipeline, not chat. Silence is the default; never send a
  "just checking in" or heartbeat message.
- **Format**: every message a person reads follows the shared output format rules, and a Slack post also follows
  the Slack rules. Read both, with the status-line scale filled in, in the prompt catalog's rendered
  `agents/hermes/slack-output.md`. Match urgency to severity; follow [[technical-writing]] for prose. Post only
  what changed since your last post.
- **Status lines**: start each line with the metric scale's Slack mark (`auto-ai-agent/reporting/metric-scale.md`,
  `slack_scale`; `prompt://dryvist/auto-ai-agent/reporting/metric-scale`).
- **Autonomous Herdr output timestamp**: when an autonomous Herdr run writes operator-visible text directly to
  output, end with the ISO-8601 timestamp using a space instead of `T` (`YYYY-MM-DD HH:MM:SS±HH:MM`, e.g.,
  `2026-12-03 09:56:34-05:00`) as the very last text, with nothing after it; exclude machine-only contracts
  such as JSON or `STATUS|ITEM|REASON`.

Gateway-to-channel mapping is environment-specific, in the operator's own local files.
