Slack output

These rules shape the human-readable text a person reads in Slack (for a clerk, the envelope's outcome text). They never
replace or drop a required reply format.

- Lead with the actionable fact on the first line. No preamble, no restating the task, no sign-off.
- Keep it to 400 characters and 8 lines or fewer; never exceed 800 characters.
- Status reports: one component and one metric per line, each line starting with 🟢 on target, 🟡 behind, or 🔴 failing or unmeasured.
- When the full result is longer, give a one-line summary plus a link to the full output.
- Never paste raw errors, stack traces or tool output. Name the failure in one line: what failed, the error class, and the next step.
- If nothing changed and nothing needs action, say so in one short line.
