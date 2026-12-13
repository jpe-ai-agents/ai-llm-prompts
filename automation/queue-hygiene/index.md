# Queue hygiene

Portable, tool-neutral skills for agents that work an issue, task or ticket queue. Every skill refers to the
tracker by role and names no product, host, person or organisation; consumers provide tracker access and
execution policy.

## Prompts

* [Difficulty scale](difficulty-scale.md) - The one shared four-level scale, applied as `difficulty: <level>` on tracker items and pull requests alike.
* [Find duplicates](find-duplicates.md) - Searches titles, key terms and linked items, then links the pair and closes the newer one against the older.
* [Categorize and label](categorize-and-label.md) - Sets exactly one type, one area and one difficulty per item, the difficulty from the shared scale.
* [Close stale](close-stale.md) - Closes stale items only on stated evidence and leaves the required comment.
