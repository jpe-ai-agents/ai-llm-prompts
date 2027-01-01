---
type: LLM Prompt Fragment
title: Shared Output Format Rules
description: How every agent shapes text a person reads, in any channel; channel fragments add only their own limits.
resource: prompt://dryvist/agents/prompts/shared/output-format
tags: [agent, shared-prefix, output, formatting]
timestamp: "2027-01-01T17:40:00Z"
status: active
consumers: [Dify, Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
- Omit empty fields and placeholders. US Eastern times. Emoji only for state.
- One event per post, two lines: mark and linked title (60 characters max), then `state · actor · reason`
  (reason up to 140 characters, omit with separator if absent). For duplicates append `· dup of` and the linked original.
- Several items: one line each, `mark linked title · what changed · actor`. The mark starts the line; a line
  without a mark starts with `•`.
- State marks: 🆕 created, ✏️ changed, ✅ done or fixed, 🚫 won't fix, ⛔ canceled, 🔁 duplicate, 🔓 reopened.
- Approval: link count and action to the full tracker search. Give approval method and expiry up front.
  Detail up to 5 items (linked name, title, `from → to`), then `…and N more` if needed.
- <!-- status-scale -->
