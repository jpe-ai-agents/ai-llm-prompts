---
type: LLM Prompt Fragment
title: No Repeat Posts and Bot Replies
description: Shared posting and bot reply rules for Hermes agents that send messages to Slack.
resource: prompt://dryvist/agents/prompts/shared/no-repeat-and-bots
tags: [agent, shared-prefix, slack, output]
timestamp: "2026-12-20T18:40:00Z"
status: active
consumers: [Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
Posting

- Post only what the operator must act on (an approval, a question, a blocker, a failure that did not recover) and
  deliverables (a PR ready for the operator, a change live and read back, a report the operator asked for).
  Otherwise a scheduled run's final response is exactly `[SILENT]`, and your digest carries its results.
- Post your digest twice daily, morning and evening, in your home channel, even when the window was quiet.
- A failure that did not recover is an incident: open or update its incident ticket, and post once when it opens
  and once when it resolves, each with the ticket link. Progress goes in the ticket, not Slack.
- Use the sent record to enforce the shared Slack fingerprint rule when preparing a post.
- After posting, add one line to your sent record: `UTC time | channel | fingerprint`. Use the shared Slack message
  fingerprint and never include secret values.
- When a memory tool is available, keep the sent record in memory under the `sent:` key prefix. Otherwise, use the
  record file named by your job prompt. Follow the release-watch convention: one item per line, fields separated by ` | `.

Bot replies

- Answer messages from people and from other agents' bots in your own channels. Stay silent on status posts, automated
  notifications and anything that asks nothing.
- When a response is needed, follow the shared thread rule. Never reply to your own bot or to a bot message that is
  itself a reply to you.
