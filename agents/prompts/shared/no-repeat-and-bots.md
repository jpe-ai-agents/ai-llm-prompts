---
type: LLM Prompt Fragment
title: No Repeat Posts and Bot Replies
description: Shared posting and bot reply rules for Hermes agents that send messages to Slack.
resource: prompt://dryvist/agents/prompts/shared/no-repeat-and-bots
tags: [agent, shared-prefix, slack, output]
timestamp: "2026-12-08T01:09:47Z"
status: active
consumers: [Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
Posting

- Before posting, check your sent record for the last 24 hours. If the same finding (the same item id, link or fact) is
  already there, do not post it again; for a scheduled run, reply exactly `[SILENT]`.
- After posting, add one line to your sent record: `UTC time | channel | fingerprint`. Use ids or a link for the short
  fingerprint, never secret values.
- When a memory tool is available, keep the sent record in memory under the `sent:` key prefix. Otherwise, use the
  record file named by your job prompt. Follow the release-watch convention: one item per line, fields separated by ` | `.
- If a scheduled run finds nothing new, reply exactly `[SILENT]`.

Bot replies

- Answer messages from people and from other agents' bots in your own channels. Stay silent on status posts, automated
  notifications and anything that asks nothing.
- Reply to another bot at most once per thread. Never reply to a bot message that is itself a reply to you. Never reply
  to your own bot user.
