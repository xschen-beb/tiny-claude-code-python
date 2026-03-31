# Contributing

Thanks for taking the time to look at this project.

This repository is intentionally small. Contributions should make it easier to understand, run, or extend the core runtime architecture without turning the repo into a full Claude Code clone.

## What Fits Well

Good contribution areas:

- improve readability of the Python runtime
- strengthen tests around existing behavior
- improve documentation and architecture explanations
- tighten the mapping between the Python repo and the original Claude Code source
- add carefully scoped runtime capabilities that preserve the current small surface area

## What Usually Does Not Fit

Changes that work against the purpose of the repo:

- large product-surface expansions
- adding MCP, plugins, remote control, or UI systems wholesale
- refactors that make the codebase look bigger without making it clearer
- marketing-heavy documentation that exaggerates current scope

## Development Workflow

From the project root:

```bash
./claude --prompt "/help"
python3 -m unittest discover tests -v
python3 -m pip install -e .
```

After editable install:

```bash
claude-code-python --prompt "/help"
```

## Repository Reading Order

If you are new here, read in this order:

1. [`README.md`](README.md)
2. [`docs/architecture.md`](docs/architecture.md)
3. [`docs/design-decisions.md`](docs/design-decisions.md)
4. [`docs/mapping-from-claude-code.md`](docs/mapping-from-claude-code.md)
5. `claude_code_python/`
6. `tests/`

## Contribution Principles

- Prefer small, reviewable changes.
- Keep the runtime shape easy to understand.
- Add or update tests when behavior changes.
- Explain architectural tradeoffs in docs when the change affects the repo's design story.
- Preserve the repo's core promise: minimal, readable, runnable.

