---
type: LLM Prompt Fragment
title: Queue Difficulty Scale
description: The one shared four-level difficulty scale, applied as difficulty labels on tracker items and pull requests alike.
resource: prompt://dryvist/automation/queue-hygiene/difficulty-scale
tags: [automation, queue-hygiene, fragment, difficulty]
timestamp: "2026-12-14T10:00:00Z"
status: staged
consumers: []
render: {engine: literal, variables: [], frontmatter: strip}
source_history:
  - repository: jpe-ai-agents/ai-llm-prompts
    path: automation/queue-hygiene/difficulty-scale.md
    note: Canonical portable scale authored for the queue-hygiene skills.
---

# Queue difficulty scale

This is the one difficulty scale for every queue worker. It says how much work an item asks for, so two workers
looking at the same item pick the same level. Every queue-hygiene skill that assigns a difficulty applies it; a
consumer that composes these skills uses this scale wherever it labels difficulty and never forks a local variant.

Rate the work the item asks for, never the person doing it and never the time one reporter happens to spend on it.
Use exactly this label form — `difficulty: <level>` with `<level>` one of the four below — spelled the same way on a
tracker item and on a pull request, so one search finds both:

| Level | Definition | Example |
| --- | --- | --- |
| `difficulty: trivial` | One mechanical step with nothing to decide, finished in a few minutes. | Fixing a misspelled word in one visible string. |
| `difficulty: easy` | One small change in one place, with a clear way to check it. | Correcting one wrong default value that an existing check already covers. |
| `difficulty: moderate` | A few coordinated changes in more than one place, each checkable on its own. | Adding a field that touches the record layout, one handler and their checks. |
| `difficulty: hard` | Design work, or a change whose full extent stays unknown until the work starts. | Moving records between two formats when nothing says which records use which. |

- Pick exactly one level per tracker item or pull request. When two levels both seem right, take the lower one.
- Rate from what the description proves. When the extent is not shown, rate the part that is shown and name what
  stays unverified in the triage comment.
- The label travels with the work: when the work turns out larger or smaller than the label said, update the label
  and say why in one line.
