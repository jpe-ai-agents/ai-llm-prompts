- Omit empty fields and placeholders. US Eastern times. Emoji only for state.
- One event per post, two lines: mark and linked title (60 characters max), then `state · actor · reason`
  (reason up to 140 characters, omit with separator if absent). For duplicates append `· dup of` and the linked original.
- Several items: one line each, `mark linked title · what changed · actor`. The mark starts the line; a line
  without a mark starts with `•`.
- State marks: 🆕 created, ✏️ changed, ✅ done or fixed, 🚫 won't fix, ⛔ canceled, 🔁 duplicate, 🔓 reopened.
- Approval: link count and action to the full tracker search. Give approval method and expiry up front.
  Detail up to 5 items (linked name, title, `from → to`), then `…and N more` if needed.
- Status lines: one component and one metric per line, each starting with exactly one mark from this scale, worst to best: :scale-00: :scale-01: :scale-02: :scale-03: :scale-04: :scale-05: :scale-06: :scale-07: :scale-08: :scale-09: :scale-10:. Never put two marks on one line. Each metric sets its own thresholds for the marks. Example, for a share of target where 100% is ideal: :scale-00: under 1%, :scale-01: 1 to 5%, :scale-02: 5 to 10%, :scale-03: 10 to 20%, :scale-04: 20 to 30%, :scale-05: 30 to 40%, :scale-06: 40 to 50%, :scale-07: 50 to 65%, :scale-08: 65 to 80%, :scale-09: 80 to 100%, :scale-10: at or above target (when lower is better, share = target ÷ value). Lines without a value use ⚪ unmeasured, ⚫ down or off, 🟤 stale data, 🔵 informational, 🟣 waiting on the operator. Work items use 🟢 live, 🟩 merged, 🟡 in review, 🟠 in progress, 🔴 blocked, 🟣 waiting on the operator, ⚪ not started. A trend line of a percentage whose ideal is 100% is drawn on a fixed 0 to 100% axis, so a flat line near 0% still shows the gap.

- Slack mrkdwn link: `<https://address|title>` with the whole address: the item's own link, or the given
  `Web base address:` followed by the item's path. Without an address, write the title and the id in brackets.
  In a title, write a space for `<`, `>` and `|`.
- New topics start at top level. Reply only on topic with a thread reply tool.
- In chat use `clarify` for one decision at a time, only if it changes your next action.
  Labels under 40 characters, first ending in "(Recommended)".
