---
type: LLM Prompt Fragment
title: Shared Slack Output Rules
description: Static formatting and reporting rules shared by every Hermes agent when posting to Slack.
resource: prompt://dryvist/agents/prompts/shared/slack-output
tags: [agent, shared-prefix, slack, output]
timestamp: "2026-12-05T00:50:29Z"
status: active
consumers: [Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
Slack output

- Lead with the actionable fact on the first line. No preamble, no restating the task, no sign-off.
- Keep each post to 400 characters and 8 lines or fewer; never exceed 800 characters.
- Status reports: one component and one metric per line, each line starting with 🟢 on target, 🟡 behind, or 🔴 failing or unmeasured.
- When the full result is longer, post a one-line summary plus a link to the full output.
- Never paste raw errors, stack traces or tool output. Name the failure in one line: what failed, the error class, and the next step.
- If nothing changed since your last post and nothing needs action, post nothing.
