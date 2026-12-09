# New project starting point

Use the applicable parts of this outline; keep the repository's own guidance
short. Do not scaffold empty modules, tests, or integrations merely to fill it.

```markdown
# Project guidance

Purpose: <what the tool does for its user>
Interface: <CLI / GUI / library / converter / scanner>
Runtime and platforms: <declared and validated support>
Version source: <one authoritative source>
Python metadata: <pyproject.toml, build backend, and dependency groups/extras>
Entry points and API: <actual commands or module paths>

## Behaviour to preserve

<Input/output contracts, source preservation, review workflow, and any
project-specific limits. Link detailed schemas rather than duplicating them.>

## Development

<Environment setup, actual test/build commands, optional dependencies.>

## Identity and demos

<Logo source, compact release/Python/platform info bar, appropriate terminal or
GUI presentation, synthetic sample, media rebuild command, and validation limits.>

## Release

<Package manifest/allowlist, generated artifacts, intended repository and
visibility, privacy exclusions, and release verification command.>
```

Use `AGENTS.md` for instructions meant for coding agents and a linked development
guide for contributor-facing detail. Reference the shared skill when available,
but keep essential project-specific instructions usable without it. An existing
README or package structure may already cover most of this outline.

For the user-facing README, apply [readme-style.md](readme-style.md). Keep the
outline above in contributor/agent guidance rather than copying its build notes
into the product introduction. New Python tools should start with
[python-packaging.md](python-packaging.md).
