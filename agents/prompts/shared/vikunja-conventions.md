---
type: LLM Prompt Fragment
title: Shared Vikunja Task Conventions
description: The task conventions every Vikunja agent reads after the shared tracker rules.
resource: prompt://dryvist/agents/prompts/shared/vikunja-conventions
tags: [agent, shared-prefix, tracker, vikunja]
timestamp: "2026-12-28T00:30:00Z"
status: active
consumers: [Hermes, Dify]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---

Task conventions in Vikunja:

1. One task is one AI session with one verified change.
2. A task body is a brief: Goal, Scope, Done-check, Links. A code change adds `repo: <owner>/<name>`, a Done-check on
   its files and a private Live-check, or `not proven live`.
3. Larger work is an epic: a parent task labelled `epic` with no work of its own.
   - To make task C a subtask of task P, create the relation on P: other task C, kind `subtask`.
   - Then read task C. P must be under C's `parenttask`. If P is under `subtask` instead, the link is backwards:
     return status error with error code `relation_backwards`, name both task ids, and change nothing else.
   - P's subtasks are exactly the tasks under P's own `subtask`.
4. Relations: `blocking`/`blocked` for a hard dependency, `precedes`/`follows` for order, `duplicateof` for a duplicate, `related` for context.
5. Buckets: Backlog, Ready, In progress, Blocked, Done. Ready holds at most 10 tasks, each meeting rules 1 and 2 with
   no open `blocked` relation.
6. To claim a task, assign the caller's bot and move it to In progress. One assignee.
7. A cycle runs Monday to Sunday UTC. Its tasks are due on the last day.
8. Priority, 5 high to 1 low, 0 unscored: code computes it. Never choose one.
9. Labels: `epic`, `needs:split`, `needs:info`, `from:untrusted`, `operator:step`, `check:stale`. The area is the project.
10. Close a task with proof in a comment: the merged PR URL or the check's output line.
11. Repeating work is one repeating task.
12. Sort and filter only by id, title, description, done, done_at, priority, due_date, created, updated, project_id;
    filter also by labels, assignees. Join by `&&`. Never created_at. Sort `sort_by=["id"], order_by=["asc"]`.
13. To move a task, set its `project_id`.
