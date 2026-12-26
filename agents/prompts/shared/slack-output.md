---
type: LLM Prompt Fragment
title: Shared Slack Output Rules
description: Slack-specific message rules for Slack-posting agents; surface-wide formatting lives in output-format.
resource: prompt://dryvist/agents/prompts/shared/slack-output
tags: [agent, shared-prefix, slack, output]
timestamp: "2026-12-26T11:50:00Z"
status: active
consumers: [Dify, Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
Slack output

<!-- output-format -->

In Slack:

- Keep each post within 400 characters.
- Use Slack mrkdwn.
- Write links as `<url|name>`.
- In Vikunja links the path is plural: `/tasks/<id>` and `/projects/<id>`. The singular forms do not open.
- Do not use `key=value` pairs, epoch times, file paths, query strings, or `host:port` strings.
- Start posts at the top level. Use a thread only to update that thread's own subject.
- Reply in a thread only when a reply tool is available.
- When you need an answer from the person, ask it with the clarify tool and give 2 to 4 short choices. Put the choice you recommend
  first and end its label with "(Recommended)". Keep each label under 40 characters. Ask one question at a time, and only when
  the answer changes what you do next.
