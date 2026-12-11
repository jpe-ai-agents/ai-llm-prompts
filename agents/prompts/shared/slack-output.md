---
type: LLM Prompt Fragment
title: Shared Slack Output Rules
description: Slack-only posting rules shared by every Hermes agent; general formatting lives in output-format.
resource: prompt://dryvist/agents/prompts/shared/slack-output
tags: [agent, shared-prefix, slack, output]
timestamp: "2026-12-11T17:40:00Z"
status: active
consumers: [Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
Slack output

<!-- output-format -->

In Slack:

- Keep a post to 400 characters and 8 lines or fewer; never exceed 800 characters.
- The follow-up for detail is a thread reply under the parent post. Without a thread-reply tool, keep only the
  headline and summary and link the full record.
