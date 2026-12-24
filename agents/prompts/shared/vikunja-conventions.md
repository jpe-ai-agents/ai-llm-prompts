---
type: LLM Prompt Fragment
title: Shared Vikunja Task Conventions
description: The task conventions every Vikunja agent reads after the shared tracker rules.
resource: prompt://dryvist/agents/prompts/shared/vikunja-conventions
tags: [agent, shared-prefix, tracker, vikunja]
timestamp: "2026-12-24T04:51:00Z"
status: active
consumers: [Hermes, Dify]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---

Task conventions in Vikunja:

1. One task is one AI session: one agent, one verified change, one done-check. Larger work is an epic.
2. A task body is a brief: Goal, Scope, Done-check, Links.
3. An epic is a parent task with the label `epic`. It holds no work of its own.
   - To make task C a subtask of task P, create the relation on P: other task C, kind `subtask`.
   - Then read task C. P must be under C's `parenttask`. If P is under C's `subtask` instead, the link is backwards:
     return status error with error code `relation_backwards`, name both task ids, and change nothing else.
   - P's subtasks are exactly the tasks under P's own `subtask`, never a task whose lists name P.
4. Relations: `blocking` and `blocked` for a hard dependency, `precedes` and `follows` for order, `duplicateof` for
   a duplicate (then close the duplicate), `related` for context.
5. Buckets: Backlog, Ready, In progress, Blocked, Done. Ready holds at most 10 tasks, each meeting rules 1 and 2 with
   no open `blocked` relation.
6. To claim a task, assign the caller's bot and move the task to In progress. One assignee.
7. A cycle runs Monday to Sunday UTC. A task planned for it is due on its last day.
8. Priority: 5 do now, 4 this cycle, 3 high, 2 medium, 1 low, 0 unset.
9. Labels: `epic`, `needs:split`, `needs:info`, `from:untrusted`, `operator:step`. The area is the project.
10. Close a task with a comment that holds its proof: the merged PR URL or the check's output line.
11. Repeating work is one repeating task.
12. Sort and filter only by id, title, description, done, done_at, priority, due_date, created, updated, project_id;
    filter also by labels, assignees. Never created_at.
    `order_by` holds one `asc` or `desc` for each field in `sort_by`, never a field name.
13. To move a task, set its `project_id`.
