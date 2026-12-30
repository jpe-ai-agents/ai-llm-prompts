# Shared Global Agent Instructions

The shared instruction files delivered to machines. Tool-native frontmatter fields remain alongside OKF
metadata in this catalog; the `instructions` package strips OKF metadata and restores the source repository
layout.

## Files

* [AI Agents Configuration](AGENTS.md) - Shared agent instruction file.
* [AI Agents Configuration](CLAUDE.md) - Shared agent instruction file.
* [Antigravity only](agentsmd/antigravity.md) - Instructions that only Antigravity loads.
* [Claude Code only](agentsmd/claude-code.md) - Shared agent instruction file.
* [Compaction instructions](agentsmd/compaction.md) - Text that a Claude Code hook prints before a compaction.
* [Codex only](agentsmd/codex.md) - Instructions that only Codex loads.
* [Container sessions only](agentsmd/container.md) - Instructions for a Claude Code session in its own container.
* [Guided tools](agentsmd/guided.md) - Work order for Codex and Antigravity.
* [OpenCode and Qwen only](agentsmd/local-model.md) - Instructions for the tools that run on a local model.
* [Code Review Instructions](agentsmd/docs/code_review_instructions.md) - Shared agent instruction file.
* [Issue Resolver](agentsmd/docs/issue-resolver.md) - Shared agent instruction file.
* [Permission System](agentsmd/docs/permission-system.md) - Shared agent instruction file.
* [Remote Commit Workflow (DECOMMISSIONED)](agentsmd/docs/remote-commit-workflow.md) - Shared agent instruction file.
* [Sandbox Environments for AI CLI Auto-Approval Workflows](agentsmd/docs/sandbox-evaluation.md) - Shared agent instruction file.
* [Tool role map example](agentsmd/docs/tool-role-map.example.md) - Public example of products that can fill shared agent roles.
* [Permissions moved to nix-claude-code](agentsmd/permissions/MOVED.md) - Shared agent instruction file.
* [Claude Projects brief](agentsmd/projects-brief.md) - Shared agent instruction file.
* [Agent Notifications](agentsmd/rules/agent-notifications.md) - Shared agent instruction file.
* [Agent and skill building standards](agentsmd/rules/on-demand/agent-standards.md) - Source-cited rules for agents, skills, and platform integrations.
* [Agent authoring standards sources](agentsmd/rules/on-demand/agent-standards-sources.md) - Dated authoring source table.
* [Platform integration building standards](agentsmd/rules/on-demand/agent-standards-platform.md) - Dify and LiteLLM rules f–g.
* [Platform integration standards sources](agentsmd/rules/on-demand/agent-standards-platform-sources.md) - Dated platform source table.
* [Brief delegates completely](agentsmd/rules/on-demand/brief-delegates.md) - What every delegate brief states, including stop thresholds and publishing scope.
* [CI Resilience](agentsmd/rules/on-demand/ci-resilience.md) - Shared agent instruction file.
* [Claude Projects](agentsmd/rules/on-demand/claude-projects.md) - Shared agent instruction file.
* [Cost-aware authoring](agentsmd/rules/on-demand/cost-aware-authoring.md) - Shared agent instruction file.
* [Data pipeline](agentsmd/rules/on-demand/data-pipeline.md) - Shared agent instruction file.
* [Delegation Trust](agentsmd/rules/on-demand/delegation-trust.md) - Shared agent instruction file.
* [Delegation routing](agentsmd/rules/on-demand/delegation-routing.md) - Who may take delegated work, and how it is placed.
* [Dependency automation](agentsmd/rules/on-demand/dependency-automation.md) - Shared agent instruction file.
* [Fleet utilization](agentsmd/rules/on-demand/fleet-utilization.md) - Shared agent instruction file.
* [Git flow](agentsmd/rules/on-demand/git-flow.md) - Shared agent instruction file.
* [Groups](agentsmd/rules/on-demand/groups.md) - The 16 groups that everything belongs to, and how to name and place it.
* [Incident management](agentsmd/rules/on-demand/incident-management.md) - Shared agent instruction file.
* [Infrastructure conventions](agentsmd/rules/on-demand/infrastructure-conventions.md) - Shared agent instruction file.
* [Local model prompt cache](agentsmd/rules/on-demand/local-llm-cache.md) - Shared agent instruction file.
* [Read logs from the log platform, never from the host](agentsmd/rules/on-demand/log-platform.md) - Shared agent instruction file.
* [Loop Cadence](agentsmd/rules/on-demand/loop-cadence.md) - Shared agent instruction file.
* [Model delegation](agentsmd/rules/on-demand/model-delegation.md) - Shared agent instruction file.
* [OpenBao plugins](agentsmd/rules/on-demand/openbao-plugins.md) - Shared agent instruction file.
* [Open Knowledge Format (OKF)](agentsmd/rules/on-demand/okf.md) - Shared agent instruction file.
* [Secrets separation](agentsmd/rules/on-demand/secrets-separation.md) - Shared agent instruction file.
* [Session Coordination](agentsmd/rules/on-demand/session-coordination.md) - Append-only shared-board monitoring and concurrent session coordination.
* [Skill Execution Integrity](agentsmd/rules/on-demand/skill-execution-integrity.md) - Shared agent instruction file.
* [Subagent Resilience](agentsmd/rules/on-demand/subagent-resilience.md) - Shared agent instruction file.
* [Task tracking](agentsmd/rules/on-demand/task-tracking.md) - Shared agent instruction file.
* [Tool Use](agentsmd/rules/on-demand/tool-use.md) - Shared agent instruction file.
* [Workspace conventions](agentsmd/rules/on-demand/workspace-conventions.md) - Shared agent instruction file.
* [Operating core](agentsmd/rules/operating-core.md) - Shared agent instruction file.
* [Pre-Integration Checklist for New Inference Backends](agentsmd/rules/pre-integration-checklist.md) - Shared agent instruction file.
* [Public Disclosure](agentsmd/rules/public-disclosure.md) - Shared agent instruction file.
* [Repo README standard](agentsmd/rules/repo-readme-standard.md) - Shared agent instruction file.
* [Review gate](agentsmd/rules/on-demand/review-gate.md) - Shared agent instruction file.
* [Rule tiers](agentsmd/rules/rule-tiers.md) - Shared agent instruction file.
* [Shell Conventions](agentsmd/rules/shell-conventions.md) - Shared agent instruction file.
* [Soul](agentsmd/rules/soul.md) - Shared agent instruction file.
* [Technical writing](agentsmd/rules/technical-writing.md) - Shared agent instruction file.
* [agentsmd/settings/skill-overrides.json](agentsmd/settings/skill-overrides.json) - Shared agent instruction file.
* [Default: Research and Explore](agentsmd/workflows/1-research-and-explore.md) - Shared agent instruction file.
* [Default: Plan](agentsmd/workflows/2-plan-and-document.md) - Shared agent instruction file.
* [Default: Define Success](agentsmd/workflows/3-define-success-and-pr.md) - Shared agent instruction file.
* [Default: Implement and Verify](agentsmd/workflows/4-implement-and-verify.md) - Shared agent instruction file.
* [Default: Finalize](agentsmd/workflows/5-finalize-and-commit.md) - Shared agent instruction file.
