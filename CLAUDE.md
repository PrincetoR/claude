# CLAUDE.md

This file provides guidance to AI assistants (Claude and others) working with this repository.

## Repository Overview

**Repository**: `PrincetoR/claude`
**Status**: Newly initialized — minimal scaffolding, project structure to be established.

Currently the repository contains only a `README.md`. All conventions documented here define the intended development standards as the project grows.

## Repository Structure

```
claude/
├── README.md       # Project overview (to be expanded)
└── CLAUDE.md       # This file — AI assistant guidance
```

As code is added, this section should be updated to reflect the real directory layout.

## Git Conventions

### Branch Naming

This repository uses a Claude-specific branching pattern for AI-assisted development sessions:

```
claude/<task-slug>-<session-id>
```

Example: `claude/claude-md-mlwahbu0x9jn4l4e-bgXdr`

- **`master`** — stable, production-ready code
- **`claude/*`** — AI-assisted feature/task branches; always branch from `master`

### Workflow

1. All AI-driven work happens on a dedicated `claude/` branch.
2. Push completed work to the designated branch with:
   ```bash
   git push -u origin <branch-name>
   ```
3. Open a pull request from the `claude/` branch into `master` for human review.
4. Never push directly to `master` without review.

### Commit Messages

Use clear, descriptive commit messages in the imperative mood:

```
Add user authentication module
Fix null pointer in payment handler
Update CLAUDE.md with build instructions
```

Avoid vague messages like `fix`, `wip`, or `update`.

## Development Workflow

> **Note**: No build system, test framework, or language has been chosen yet. Update this section when the project stack is decided.

### Recommended Setup Steps (once stack is chosen)

1. Document the language/runtime version requirements here.
2. Document the dependency installation command (e.g., `npm install`, `pip install -r requirements.txt`).
3. Document how to run the project locally.
4. Document how to run tests.
5. Document how to lint/format code.

### Example placeholders to fill in:

```bash
# Install dependencies
<install command>

# Run the project
<run command>

# Run tests
<test command>

# Lint / format
<lint command>
```

## Code Conventions

Since no language or framework has been chosen yet, the following are language-agnostic principles:

- **Simplicity first**: Prefer the simplest solution that satisfies the requirement.
- **No premature abstraction**: Don't create helpers or abstractions for one-time use.
- **Delete dead code**: Remove unused code rather than commenting it out.
- **No backward-compatibility shims**: If something is removed, remove it fully.
- **Validate at boundaries only**: Trust internal functions; validate user input and external API responses.
- **Minimal dependencies**: Add external dependencies deliberately; prefer standard library equivalents.

## AI Assistant Guidelines

When working on this repository as an AI assistant, follow these rules:

### Before Making Changes

- Read existing files before modifying them.
- Understand the codebase context before proposing solutions.
- Use the todo list to plan multi-step tasks and track progress.

### Making Changes

- Only modify what is necessary for the task at hand.
- Do not refactor, add comments, or clean up surrounding code unless explicitly asked.
- Do not add error handling for scenarios that cannot occur.
- Do not introduce new dependencies without clear justification.

### Git Operations

- Always work on the designated `claude/` branch for the session.
- Commit changes with descriptive messages after completing logical units of work.
- Push with: `git push -u origin <branch-name>`
- Never push to `master` directly.

### Security

- Never introduce vulnerabilities: avoid command injection, XSS, SQL injection, insecure deserialization, and other OWASP Top 10 issues.
- Never commit secrets, credentials, API keys, or tokens.
- Validate and sanitize all user-supplied input at system boundaries.

## Configuration

| Setting | Value |
|---|---|
| Remote | `origin` → `http://local_proxy@127.0.0.1:26307/git/PrincetoR/claude` |
| Default branch | `master` |
| GC auto | disabled (`gc.auto = 0`) |

## Updating This File

This file should be updated whenever:

- A language, framework, or runtime is chosen.
- A build system or dependency manager is added.
- A test framework is configured.
- CI/CD pipelines are set up.
- New architectural decisions are made.
- Coding conventions are established or changed.

Keep this file accurate — it is the primary reference for any AI assistant or new contributor working on this project.
