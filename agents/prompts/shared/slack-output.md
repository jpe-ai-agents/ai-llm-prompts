---
type: LLM Prompt Fragment
title: Shared Slack Output Rules
description: Slack-specific message rules for Slack-posting agents; surface-wide formatting lives in output-format.
resource: prompt://dryvist/agents/prompts/shared/slack-output
tags: [agent, shared-prefix, slack, output]
timestamp: "2027-01-01T16:43:00Z"
status: active
consumers: [Dify, Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
<!-- output-format -->

- Slack mrkdwn link: `<https://address|title>` with the whole address: the item's own link, or the given
  `Web base address:` followed by the item's path. Without an address, write the title and the id in brackets.
  In a title, write a space for `<`, `>` and `|`.
- New topics start at top level. Reply only on topic with a thread reply tool.
- In chat use `clarify` for one decision at a time, only if it changes your next action.
  Labels under 40 characters, first ending in "(Recommended)".
