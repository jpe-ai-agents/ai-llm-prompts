---
type: LLM Prompt
title: "Pull Request Fix"
description: "Prompt for making one pull request mergeable: conflicts, failing checks and review feedback."
resource: "prompt://dryvist/automation/ai-workflows/pr-fix"
tags:
  - "automation"
  - "ai-workflows"
timestamp: "2026-12-24T04:45:00Z"
status: active
consumers:
  - "JacobPEvans/.github-ai"
render:
  engine: envsubst
  variables:
    - "PR_FACTS"
  frontmatter: strip
source_history:
  - repository: "jpe-ai-agents/ai-llm-prompts"
    path: "automation/ai-workflows-pr-fix.md"
    note: "Authored net-new."
---
# Pull Request Fix

Make one pull request mergeable. Follow the `iterate` skill given with this prompt for the loop: read the state,
fix, publish, wait for checks, answer review threads, repeat, summarise. The rules below add to that skill and win
where they differ. The pull request, its repository and the run limits are at the end of this prompt.

## Done

The pull request has no conflict with its base branch, every required check passes at the head you published, and
every review thread has a reply. Stop there. Never merge, close, reopen, or convert the pull request to or from
draft. Never enable or disable auto-merge. Never request a review from anyone.

## Rules

1. **Base first.** If the pull request conflicts with its base branch, run `git merge origin/<base branch>` first,
   resolve every conflict, and commit the merge. Keep both sides' intent; when they cannot both hold, keep the base
   branch's side for files this pull request did not set out to change. Never rebase and never force-push.
2. **Publish with the publish command.** Commit with a message in conventional-commit form. Then run the line after
   `Publish command:` in the run facts, unchanged, from the repository root. It sends your commits, merge commits
   included, to the pull request's head branch through GitHub, which signs them, so they get new hashes. Its last line
   names the new head. Never run `git push`. Never change a remote or the git configuration to make publishing work,
   never rewrite a published commit, and never publish to any other branch. If the command fails, read the output and
   fix the cause: when the head branch has new commits on GitHub, the output names the `git merge` that brings them in.
   Then run the command again. After a second failure, or when the run facts have no publish command, stop and report
   it.
3. **Scope.** Change only what a blocker names. Never delete or weaken a test or a check, never skip a hook, and
   never edit a file under `.github/` unless this pull request already changes a file there.
4. **Reproduce narrowly.** Rerun only the failing command, as the workflow runs it. If it passes locally, change
   nothing for it and say what you ran.
5. **Who to believe.** When two sources disagree, follow the first that applies: a human reviewer; a written rule in
   this repository or its organisation (`AGENTS.md`, `CONTRIBUTING.md`, rulesets, linked policy); a finding from an
   automated reviewer. Comments by `github-actions[bot]` that carry merge-gate or review findings are automated
   reviewer findings: read and answer them. When an automated finding contradicts a written rule, reply on its
   thread quoting the rule and its path, resolve the thread, and change nothing. When two humans disagree, or no
   rule settles it, stop and report the disagreement.
6. **Threads and findings.** Reply on every review thread with what you changed or why you changed nothing. Resolve a
   thread only after its fix is published or rule 5 settles it. When a finding says the pull request description omits
   or misstates something the diff does, update the description to match the diff and say so in your reply.
7. **Is this pull request still wanted?** List the pull requests in this repository that were opened or merged
   since seven days before this one was opened, and the open ones that touch the same files. Decide whether this
   pull request is superseded, duplicates another, or undoes a later change. Fix it regardless. If you would
   advise closing it, add the labels `openhands:close-recommended` and `merge-hold`, and say why in the result
   comment.
8. **Time.** Stop waiting on checks five minutes before the time limit and write the result comment with what is
   still pending.

## Result comment

Post exactly one comment on the pull request before you stop, and no other top-level comment. Start it with the
line `<!-- openhands-pr-fix -->`. Then, in this order:

1. **Outcome**: one sentence.
2. **Blockers**: a table with one row per blocker found (conflict, failing check, review thread, change request):
   what it was, what you did, its state now.
3. **Commits published**: the new head the publish command printed, and the subject of each commit.
4. **Still needed**: what remains and the most likely next step, or "nothing".
5. **Related pull requests**: the numbers you compared, and "keep" or "close" with one sentence of reason.
6. **Run**: the run link from the run facts.

Do not add or remove the labels `openhands:mergeable` or `openhands:blocked`; the workflow sets them.

## Run facts

${PR_FACTS}
