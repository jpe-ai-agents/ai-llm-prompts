---
name: session-coordination
description: Runtime-neutral protocol for concurrent agent sessions — session identity, claim-before-work, per-resource expiring locks with fencing, and hand-off; enforcement lives server-side, this file is the shared contract
type: LLM Prompt
title: "Session Coordination"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/session-coordination"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-31T14:55:40Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/rules/on-demand/session-coordination.md"
    note: Migrated from the instruction repository.
---

# Session Coordination

Many agent sessions run at once, across runtimes. This rule is the one
contract they all follow so they stop colliding. It uses only systems that
already exist (GitHub, the secrets engine's KV store, the IaC platform's
workspace locks). There is no coordination daemon and no global mutex — a
global cross-system lease was tried once and retired for coupling independent
systems; it stays retired. Locks are per-resource, always expire, and can
always be overridden after expiry. Tracking:
dryvist/ai-assistant-instructions#749.

Enforcement lives **server-side** (branch rulesets, merge queues, CAS writes,
workspace-lock 409s). This file makes every runtime a well-behaved client;
it is not itself the safety mechanism.

## Session identity

### Herdr placement and names

Follow [AGENTS.md](../../../AGENTS.md), "Herdr placement and names", for the global placement override.
Follow [model-delegation.md](model-delegation.md) for target selection and unavailable-Herdr fallback.

### Coordination identity

Every session mints one identity at start and uses it everywhere:

```text
<runtime>-<host>-<8hex>        # example: claude-mbp-03a3a401
```

- `runtime`: `claude`, `codex`, `agy`, `hermes`, or the CLI's short name.
- `host`: short hostname.
- `8hex`: first 8 hex chars of the session/conversation id; if the runtime
  exposes none, generate once: `openssl rand -hex 4`.

Stamp it into branch names, worktree names, lock records, workspace lock
descriptions, and PR bodies. It is how another session (or the user) finds
out who holds what.

## Shared board

A shared board file is an append-only record, not an inbox to read. A message for one session goes to it directly
(`SendMessage`), with one line on the board as the record. A session reads the lines since its start once, then arms ONE
`Monitor` on new lines, filtered to its own name and ALL, and arms it again when it ends:
`tail -n 0 -F <board> | grep -E --line-buffered -- '-> [^:]*(<name>|ALL)'`. No wait loop and no repeated reading of the
tail: each read sends the whole context again.

## Claim before work (GitHub-native)

Before starting on an issue, bug, or feature:

1. **Look for an existing claim.** An open PR or an assigned issue that
   covers the same work is a claim:

   ```bash
   gh pr list --state open --json number,headRefName,title,body
   gh issue view <n> --json assignees
   ```

   If claimed, do not duplicate — pick other work, or offer consolidation
   (comment on the PR/issue with your session id and intent; the earliest
   claim wins unless its session is dead).

2. **Claim.** Self-assign the issue (when one exists) and open a PR **at first
   commit**. Keep it a draft while you write, and set it to ready as soon as it is
   finished. The open PR is the presence signal every runtime
   can read. Put the session id in the PR body. The org workflow arms eligible
   PRs; agents never arm auto-merge. Only where the live ruleset requires the gate context,
   [review-gate.md](review-gate.md) replaces this existing merge behavior.

3. **Release.** Merging or closing releases the claim.
   An abandoned claim is steal-able: an open PR with no new commits and no
   author activity for 24h, or whose session is known dead, may be taken over
   — comment first, then continue on a **new branch** (never push to another
   session's branch).

## One session, one branch

Branches follow `<type>/<issue>-<sid8>-<slug>`, `<type>` being the Conventional Commits type (see the git-flow rule).
Never check out, commit to, or push another session's branch. This makes
git-level push races structurally impossible; there are no git locks to take.

## Per-resource locks (deploy-adjacent resources only)

Shared mutable resources that git cannot serialize — an inventory group
converge, a shared publish target — take a KV lock in the secrets engine.
Never lock what a native arbiter already owns (the IaC platform queues its
own workspace runs; GitHub queues its own merges).

Lock record, one KV entry per resource at `secret/locks/<domain>/<resource>`:

```json
{
  "holder": "claude-mbp-03a3a401",
  "acquired_at": "2026-07-17T06:40:00Z",
  "expires_at": "2026-07-17T07:10:00Z",
  "fence": 7,
  "note": "converging media inventory group"
}
```

- **Acquire.** First-ever use of a path = create-if-absent:
  `bao kv put -cas=0 secret/locks/<d>/<r> ...`. Once a lock record exists,
  KV-v2 metadata persists across releases, so `cas=0` fails forever after —
  acquire a released or expired lock by reading the record, verifying it is
  released or past `expires_at`, then writing with `-cas=<latest-version>`.
  A CAS failure means someone holds it (or beat you to it) — read the
  record, report holder and expiry, back off with jitter or pick other
  work. Never busy-wait.
- **Renew** (holder only) = `-cas=<current-version>` with a later
  `expires_at`. Renew before expiry for long work; a session that cannot
  renew has lost the lock and MUST stop the protected work.
- **Release** (holder only) = `-cas=<current-version>` writing
  `{"released": true}`. Never delete the version — a deleted version reads
  back as 404, hiding the version number the next acquirer's CAS write
  needs. Always release on clean exit.
- **Steal** — only when `expires_at` is in the past (allow ≥60s clock-skew
  margin): re-read, then write with `-cas=<version-you-read>` and
  `fence: <old fence + 1>`. **Never delete metadata to steal** — a metadata
  delete can destroy a lock someone else just acquired. A failed CAS on steal
  means you lost the race; re-read and re-evaluate.
- **Fencing.** Carry the `fence` value into the protected operation's logs
  and artifacts, so work from a stale holder is detectable after a steal.
- **TTL sizing.** `expires_at` = now + expected work + margin; keep it short
  (minutes, not hours) — crashed sessions are the norm, and expiry is the
  cleanup. Sessions die without releasing; that must never require the operator.

## Workspace locks (IaC platform)

The lock action itself is the decision — checking first and planning after is
a race. Plan **and** apply under the lock; put the JSON lock record above in
the lock description. Override only after `expires_at`, after re-reading to
confirm the holder has not changed, using the platform's normal unlock — and
announce it (see notifications). Details live in the infra skills.

## Hand-off and hand-back

To consolidate overlapping work onto one session:

- The yielding session pushes its branch, notes state in the open PR
  (done / remaining / gotchas), unassigns itself, and comments
  `handing off to <session-id>`.
- The receiving session self-assigns and continues on the yielded branch, in
  the same open PR, with follow-up commits. It never opens a replacement PR.
- Hand-back is the same protocol in reverse. The PR trail is the transfer
  record; no side channel required.

Inside a Claude project, the coordinator handles hand-off: see
`claude-projects.md`.

## Notifications (advisory)

Publish steals, overrides, and hand-offs to the existing ntfy topic `coord`
(`curl -d "<session-id>: stole lock <domain>/<resource> (fence n)" <ntfy>/coord`).
Advisory only — never a gate.

## Promotion follow-through

A develop→main promotion is a two-step contract (see the git-flow rule):
merge, then the deployment-file move in every consumer (on the consumer's
deploy branch). The promoting session verifies both steps — do not hand back or
report done after the merge alone.

## Crash recovery expectations

- Locks: expire on their own; the next contender steals cleanly.
- Claims: open PRs persist; the 24h-stale rule above unblocks them.
- Worktrees: a dead session's worktree is reaped by the normal sweep once its
  branch's PR is closed/merged — session-id naming ties the two together.
