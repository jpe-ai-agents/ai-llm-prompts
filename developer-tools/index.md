# Developer Tools

Prompts injected by development workflows, scheduled jobs, guards, and hooks.

## Prompts

* [Git command block template](git-command-block.md) - Shared model-visible wrapper for blocked git and GitHub command reasons.
* [GitHub review-thread guidance](git-review-thread-guidance.md) - Model-visible denial reason for non-resolvable top-level PR review comments.
* [Inline Nix script block guidance](inline-nix-script-block.md) - Model-visible denial reason for complex shell code embedded in Nix.
* [Inline workflow script block guidance](inline-workflow-script-block.md) - Model-visible denial reason for complex shell code embedded in workflow YAML.
* [Main-branch edit block guidance](main-branch-edit-block.md) - Model-visible reason returned when an edit targets the main branch.
* [Private infrastructure leak block guidance](private-infrastructure-leak-block.md) - Denial guidance for leaked infrastructure identifiers.
* [Public disclosure judge](public-disclosure-judge.md) - Fail-closed classifier for public disclosures that allows WHAT-only descriptions of code behavior.
