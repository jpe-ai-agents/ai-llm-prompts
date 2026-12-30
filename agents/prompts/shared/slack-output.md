---
type: LLM Prompt Fragment
title: Shared Slack Output Rules
description: Slack-specific message rules for Slack-posting agents; surface-wide formatting lives in output-format.
resource: prompt://dryvist/agents/prompts/shared/slack-output
tags: [agent, shared-prefix, slack, output]
timestamp: "2026-12-27T19:15:00Z"
status: active
consumers: [Dify, Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
<!-- output-format -->

- Slack mrkdwn: `<url|name>`. New topics start at top level. Reply only on topic with a thread reply tool.
- In chat use `clarify` for one decision at a time, only if it changes your next action.
  Labels under 40 characters, first ending in "(Recommended)".
