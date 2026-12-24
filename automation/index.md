# Automation

Prompts and reusable fragments for repository automation, and dormant workflow references.

## Prompts

* [Policy Rubric Sources](policy-gate-src/index.md) - Shared gomplate template, rubric inputs, and render checks.
* [Docs Drift Render Template](ai-workflows-docs-drift.prompt.yml.tmpl) - Renders the workflow prompt from the canonical agent prompt.
* [Dependency Review Render Template](ai-workflows-dep-review.md.tmpl) - Renders the workflow prompt from the canonical agent prompt.
* [Policy Gate](ai-workflows-policy-gate.prompt.yml) - Structured pull-request policy checks.
* [Security Review](ai-workflows-security-review.prompt.yml) - Structured pull-request security review.
* [Semantic Review](ai-workflows-semantic-review.prompt.yml) - Structured pull-request semantic review.
* [Semantic Gaps](ai-workflows-semantic-gaps.prompt.yml) - Lists where a pull request's text and diff differ.
* [Semantic Proof](ai-workflows-semantic-proof.prompt.yml) - Proves each listed gap from the diff.
* [Leak Review](ai-workflows-leak-review.prompt.yml) - Structured public-disclosure review.
* [Code Review](ai-workflows-code-review.prompt.yml) - Structured pull-request code review.
* [Docs Drift](ai-workflows-docs-drift.prompt.yml) - Documentation drift analysis.
* [Repository Hygiene](ai-workflows-repo-hygiene.prompt.yml) - Repository hygiene analysis.
* [Thread Triage](ai-workflows-thread-triage.prompt.yml) - Pull-request review-thread triage.
* [Testing Agents](testing/index.md) - Portable instruction bodies for specialized browser and UI-testing agents.
* [CI Workbook](ci-workbook/index.md) - Known CI failure signatures with their class, match pattern and fix recipe.
* [Queue Hygiene](queue-hygiene/index.md) - Portable, tool-neutral skills for duplicate, label, and stale-item hygiene on any tracker queue.
* [DRY Enforcer Agent](ai-workflows-agent-dry-enforcer.md) - Dormant Copilot agent profile for code simplification and DRY enforcement.
* [Issue Analyst Agent](ai-workflows-agent-issue-analyst.md) - Dormant Copilot agent profile for issue-intent analysis.
* [Label Expert Agent](ai-workflows-agent-label-expert.md) - Dormant Copilot agent profile for canonical issue labeling.
* [Momentum Analyst Agent](ai-workflows-agent-momentum-analyst.md) - Dormant Copilot agent profile for development-momentum analysis.
* [Best Practices Recommender](ai-workflows-best-practices.md) - Weekly repository-practices audit prompt.
* [CI Failure Issue](ai-workflows-ci-fail-issue.md) - Dormant prompt for creating an issue from a main-branch CI failure.
* [CI Failure Auto-Fix](ai-workflows-ci-fix.md) - Prompt for diagnosing and minimally fixing CI failures.
* [Conflict Fix](ai-workflows-conflict-fix.md) - Prompt for re-applying a conflicted pull request's change onto the current base branch.
* [Code Simplifier](ai-workflows-code-simplifier.md) - Behavior-preserving code simplification prompt.
* [Dependency Update Risk Review](ai-workflows-dep-review.md) - Advisory dependency-update risk review prompt.
* [DRY Principles](ai-workflows-dry-principles-fragment.md) - Reusable code-simplification and duplication rules.
* [Issue Analysis](ai-workflows-issue-analysis-fragment.md) - Reusable issue categorization and duplicate-detection rules.
* [Issue Hygiene](ai-workflows-issue-hygiene.md) - Issue duplicate and housekeeping analysis prompt.
* [Issue Linker](ai-workflows-issue-linker.md) - PR-to-issue association and lifecycle prompt.
* [Issue Auto-Resolver](ai-workflows-issue-resolver.md) - Prompt for implementing a minimal fix for one GitHub issue.
* [Issue Sweeper](ai-workflows-issue-sweeper.md) - Weekly issue status-analysis prompt.
* [Issue Triage](ai-workflows-issue-triage.md) - Issue categorization, deduplication, and labeling prompt.
* [Label Sync](ai-workflows-label-sync.md) - Canonical repository-label synchronization prompt.
* [Merge Momentum](ai-workflows-merge-momentum-fragment.md) - Reusable development-direction analysis rules.
* [Next Steps](ai-workflows-next-steps.md) - Development-momentum analysis prompt.
* [Docs Sync](ai-workflows-docs-sync.md) - Per-merge private-docs correction prompt, triggered once per merged pull request.
* [Post-Merge Docs Review](ai-workflows-post-merge-docs-review.md) - Post-merge documentation quality review prompt.
* [Post-Merge Test Coverage](ai-workflows-post-merge-tests.md) - Post-merge test-coverage improvement prompt.
* [PR Review Responder](ai-workflows-pr-review-responder.md) - Prompt for evaluating and resolving pull-request feedback.
* [Pull Request Fix](ai-workflows-pr-fix.md) - Prompt for making one pull request mergeable across conflicts, failing checks and review feedback.
* [AI Provenance Footer](ai-workflows-provenance-footer.md) - Canonical provenance footer fragment for AI-created pull requests.
* [Release Notes](ai-workflows-release-notes.md) - Release-highlight drafting prompt.
* [Repository Orchestrator](ai-workflows-repo-orchestrator.md) - Multi-repository workflow dispatch prompt.
* [CI Failure Doctor](ci-failure-doctor.md) - Investigates failed GitHub Actions runs and reports root causes and remediation.
* [Daily Malicious Code Scan](daily-malicious-code-scan.md) - Reviews recent code changes for malicious behavior and supply-chain compromise indicators.
* [Dependabot PR Bundler](dependabot-pr-bundler.md) - Bundles compatible dependency security updates into tested draft pull requests.
* [GitHub Agentic Workflows Reference Template](gh-aw-reference-template.md) - Historical, non-production example of the retired GH-AW workflow format.
* [OpenHands weekly repository-fit audit](openhands-repo-fit-audit.md) - Scheduled read-only audit of one public repository per week.
* [OpenHands pull request review guide](openhands-review-guide.md) - Rules the OpenHands reviewer applies to every pull request, and when it blocks.
* [Vikunja task to pull request](openhands-vikunja-ticket-to-pr.md) - OpenHands prompt that turns one Vikunja task into a ready-for-review pull request.
* [Public Docs Updater](public-docs-updater.md) - Reviews recent public repository activity and prepares one safe documentation update.
* [Repository Health Audit](repo-health-audit.md) - Audits repository automation, security, and maintenance health and files structured findings.
* [Deploy Routines Reference](deploy-reference.md) - Historical auto-deployment prompt retained from the broken RemoteTrigger workflow.
* [Issue Solver](issue-solver.md) - GitHub Actions task-driver prompt for resolving one Linear task.
* [Prerequisites](fragment-prerequisites.md) - Shared runtime tools and environment prerequisites; still consumed by issue-solver.
* [Sub-Issue Closer](sub-issue-closer.md) - Recursively closes parent issues after every tracked sub-issue is complete.
* [Untrusted Sandbox Preflight Hello](agent-sandbox-zcode-preflight.md) - One-line preflight prompt that proves the
  untrusted sandbox model path answers before a job starts.
