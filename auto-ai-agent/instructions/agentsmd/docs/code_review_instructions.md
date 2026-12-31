---
type: LLM Prompt
title: "Code Review Instructions"
description: "Shared global agent instructions for Code Review Instructions."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/docs/code_review_instructions"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-11-11T14:45:53Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/docs/code_review_instructions.md"
    note: Migrated from the instruction repository.
---
# Code Review Instructions

Standardized code review guidelines for AI-assisted development across Gemini Code Assist, Claude Code, and GitHub Copilot.

## Review Framework

Apply the review-gate rule (`auto-ai-agent/instructions/agentsmd/rules/on-demand/review-gate.md`) and review
correctness, security, performance and efficiency, maintainability, and consistency and style.

## Review Scope & Severity

- Skip lockfiles, generated files, and what a CI check already enforces.
- Read every change to a check itself, and block one that weakens it.
- Cite the file and line for every finding about behavior, or the command that shows it.
- When a finding identifies a pattern, check the rest of the change for the same case.
- Compare the description, comments and neighboring rules with the code, and confirm that every named test exists.
- For a guard or a parser, try incomplete output, unread arguments and other forms of the same flag.

### Required Changes (Block Merge)

- Security vulnerabilities (injection, missing access control, vulnerable dependencies) or hardcoded secrets
- Logic errors or missing edge case handling
- Type safety violations or API misuse
- Test failures or missing critical tests
- Broken dependency management

### Suggested Changes (Should Address)

- Performance optimizations and efficiency improvements
- Code clarity and maintainability enhancements
- Documentation improvements
- Consistency with project standards
- Code duplication opportunities

### Optional Changes (Nice to Have)

- Style preferences that don't affect functionality
- Alternative approaches or refactoring suggestions
- Minor naming improvements
- Optimization opportunities with minimal impact

## AI Assistant-Specific Guidance

### Gemini Code Assist (`.gemini/config.yaml`)

Configure to prioritize:

- Correctness checks (logic and type safety)
- Security analysis (secrets, injection risks)
- Maintainability evaluation (naming, complexity)
- Efficiency review (algorithmic analysis)

Set `minimumSeverity` to catch all issues, then filter in reviews.

### GitHub Copilot

Use inline suggestions for:

- Real-time syntax and style feedback
- Quick refactoring suggestions
- Type safety completions
- Documentation generation

## Project-Specific Rules

These rules are unique to this codebase and must be enforced during reviews:

- **Skill frontmatter**: Skills, agents, and rules use valid YAML frontmatter with `name` and `description`.
- **Portable paths**: No absolute user paths (`/Users/*`, `/home/*`, `$HOME/*`, `~/*`). Use relative paths, env vars, or PATH lookup
- **No bash `for` loops**: They break permission matching. Use parallel commands or tool-native batch operations
- **Naming conventions**: Skills use `noun-pattern`, agents use `noun-doer`
- **Log format**: Use `YYYY-MM-DD HH:mm:ss [LEVEL] {message}`

## Review Checklist

Before merging any change:

- [ ] No hardcoded secrets or credentials
- [ ] All external input validated and sanitized
- [ ] Error handling implemented for failure paths
- [ ] Tests pass and cover normal + edge cases
- [ ] Type safety verified (no implicit any)
- [ ] Performance acceptable (no obvious O(n²) or N+1 queries)
- [ ] Code follows project style guide
- [ ] Naming is clear and descriptive
- [ ] Complex logic documented with comments
- [ ] No code duplication or DRY violations

## Related Documentation

- `/code-quality-standards` skill (in the `code-standards` plugin) — Universal coding standards
- `/review-standards` skill (in the `code-standards` plugin) — Coding style and conventions
