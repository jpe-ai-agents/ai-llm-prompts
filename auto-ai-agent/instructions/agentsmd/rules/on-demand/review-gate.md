---
name: review-gate
description: First code review check for custom code and reuse.
type: LLM Prompt
title: "Review gate"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/review-gate"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-20T20:02:53Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history: []
---

# Review gate

Before any other review check, ask whether the change adds or edits custom code: a script, a hand-written service unit, timer or scheduled job, or glue code. The last paragraph lists what is not custom code.

If it does, apply the tool-choice order in `AGENTS.md`. If a rung before writing code does the same, the verdict is CHANGES and the finding names it.

If none does, the change must show what that rule requires and cite the repository owner's recorded approval. Otherwise the verdict is CHANGES.

Then apply the DRY principle of the code review instructions to mechanisms as well as code. A second copy of a mechanism that
already exists, or a value hard-coded for one consumer that should be a parameter, is CHANGES.

These are not custom code: configuration of existing software, including a unit or schedule that a maintained package ships, a maintained tool's own plugin or module, and a test case
that runs under the test framework the repository already uses. A new test runner, harness, or helper script is custom code.

## Weakened checks

The session that reads a pull request judges weakened checks itself, on every pull request, whatever the AI review
says: a test, lint rule or CI check that can no longer catch a failure while the behavior it verifies stays, such as
an added `failed_when: false`, `ignore_errors`, skip or `noqa`. Such a change is CHANGES. A check removed together
with its feature is fine.

An AI review without an answer is no verdict. Repeat it, at most three tries for one head; after the third the review
stays open and red, and nobody merges the pull request on it.

## Who launches the review

The review that feeds a merge gate is launched by a seat that did not author the head. Its verdict file carries
`model:`, `call_id:`, `head:` and a last line `VERDICT: MERGE` or `VERDICT: CHANGES`. A launch is one read-only
review call with the standard brief, starting with the check above. Every executor brief states that no agent
runs `git town undo`; recovery is by hand: read the status and the reflog, then fix the one ref.

## Exact-head merge contract

Apply this section only where the live ruleset requires `gate / AI Merge Gate`. Read that ruleset first. Elsewhere,
existing readiness checks, fast-path labels and org `pr-automerge` behavior remain unchanged until the gate PR
replaces them. An absent, not-yet-required gate is not a blocker; do not apply this rollout estate-wide.

Use one native reusable workflow, called through the standard caller job `gate`, with `needs:` jobs chaining
classification, review and the final gate. Classify risky changes
deterministically first: protected paths, deletions and public-sandbox App identities are risky and cannot be
downgraded. Keep the protected-path set explicit in the reusable workflow configuration, including OpenBao,
secrets, rulesets and permission-bearing workflows.

The trivial allowlist contains only documentation/Markdown, Renovate patch or lockfile updates, and reformatting
verified by the formatter. For an allowlisted candidate, a trusted local decision on a self-hosted runner must
confirm trivial or downgrade to standard within 60 seconds. Error, timeout, ambiguity or missing evidence means
standard. PR-controlled code or a public sandbox cannot make this decision.

Standard changes require blocking `verdict.yml` and `dogfood-policy-gate.yml` verdicts in the chain. Qodo PR-Agent
is advisory. IaC adds a separate required saved-plan context that fails on destroy or replacement; inspect the
actual saved plan, not a textual assertion. Configure branch protection with exactly the gate's required contexts
(including that IaC context where applicable); advisory checks are not required contexts.

The gate approves; the PR author never approves their own PR. The owning agent handles risky changes only after
independent `agy` review. Public-sandbox changes additionally require a leak scan and manual merge, never auto-merge.
Immediately before an eligible merge, verify the current head SHA, classification, required gate results,
approval identity and unresolved threads. After that exact-head verification, use native
`gh pr merge --auto --match-head-commit <sha>` with the repository's merge method. A head change invalidates the
verification. The existing `merge.sh` fallback must exclude cancelled advisory checks from blockers while still
requiring every gate context; never bypass a required failure. Adopt a merge queue only when queued batches are
rechecked by the same gates.
