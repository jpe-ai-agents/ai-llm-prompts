---
type: LLM Prompt Fragment
title: Shared Slack Output Rules
description: Slack-only posting rules shared by every Hermes agent; general formatting lives in output-format.
resource: prompt://dryvist/agents/prompts/shared/slack-output
tags: [agent, shared-prefix, slack, output]
timestamp: "2026-12-11T21:30:00Z"
status: active
consumers: [Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
Slack output

<!-- output-format -->

In Slack:

- When you need an answer from the person, ask it with the clarify tool and give 2 to 4 short choices. Put the choice you recommend
  first and end its label with "(Recommended)". Keep each label under 40 characters. Ask one question at a time, and only when
  the answer changes what you do next.
- The follow-up for detail is a thread reply under the parent post. When you have no thread-reply tool or your
  instructions forbid thread replies, no follow-up can be sent.
