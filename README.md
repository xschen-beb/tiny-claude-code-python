# Tiny Claude Code Python

A minimal, readable Python reimplementation of Claude Code's core runtime architecture.

This repo is built for people who want to understand how an agentic CLI is structured without dragging in the entire product surface of the original codebase.

## Why This Exists

Claude Code is interesting for its runtime shape:

- a thin CLI entry
- command and tool registries
- a session-level query engine
- a turn-level query loop
- tool-use / tool-result orchestration

The original project is much larger because it needs UI, remote features, policy layers, MCP integration, plugins, telemetry, and many product-specific concerns.

This repo keeps the architecture that matters and removes the rest.

## What You Get

- A real CLI you can run immediately
- A compact Python runtime with clear boundaries
- Offline-friendly editable install
- Contract tests and install-path tests
- A direct mapping back to the original Claude Code source
- Reference notes for side-by-side architecture reading

## Quickstart

Run from the repo root:

```bash
./claude --prompt "/help"
python3 -m claude_code_python --prompt "list files in current directory"
python3 -m unittest discover tests -v
```

Install in editable mode:

```bash
python3 -m pip install -e .
tiny-claude-code-python --prompt "/help"
claude-code-python --prompt "/help"
```

## Demo

Show available commands:

```bash
./claude --prompt "/help"
```

List files in the current directory:

```bash
python3 -m claude_code_python --prompt "list files in current directory"
```

Read a file through the runtime:

```bash
python3 -m claude_code_python --prompt "read file README.md"
```

## Architecture At A Glance

```text
CLI
  -> commands
  -> tools
  -> QueryEngine
  -> query loop
  -> tool execution
  -> assistant summary
```

More detail:

- [Architecture](docs/architecture.md)
- [Design Decisions](docs/design-decisions.md)
- [Mapping From Claude Code](docs/mapping-from-claude-code.md)
- [Reference Notes](docs/reference/README.md)
- [Contributing](CONTRIBUTING.md)

## Project Layout

```text
.
├── claude                     # repo-root launcher
├── build_backend.py           # lightweight in-repo packaging backend
├── pyproject.toml
├── README.md
├── claude_code_python/        # core runtime package
│   ├── main.py
│   ├── commands.py
│   ├── tools.py
│   ├── tool_base.py
│   ├── query_engine.py
│   ├── query_loop.py
│   ├── context.py
│   ├── history.py
│   └── messages.py
├── docs/
│   ├── architecture.md
│   ├── design-decisions.md
│   ├── mapping-from-claude-code.md
│   └── reference/README.md
└── tests/
```

## Design Principles

- Small surface area over feature sprawl
- Readability over cleverness
- Real tests over mock-heavy demos
- Product-style repo presentation without fake scope
- Direct architectural mapping over loose inspiration

## Relationship To Claude Code

This project is not a full clone.

It preserves the core architecture of Claude Code in a smaller form:

- `main.tsx` -> `claude_code_python/main.py`
- `commands.ts` -> `claude_code_python/commands.py`
- `Tool.ts` / `tools.ts` -> `tool_base.py` / `tools.py`
- `QueryEngine.ts` -> `query_engine.py`
- `query.ts` -> `query_loop.py`
- `context.ts` -> `context.py`
- `history.ts` -> `history.py`

This public repo keeps the mapping and reference notes, but does not republish raw source snapshots from the original project.

## Testing

This repo has real verification, not placeholder examples.

Current tests cover:

- runtime registries
- query engine behavior
- history persistence
- launcher behavior
- packaging backend behavior
- offline editable install

Run all tests:

```bash
python3 -m unittest discover tests -v
```

## Roadmap

- Add a pluggable real LLM backend alongside the rule-based backend
- Expand the tool set while keeping the runtime small
- Add richer architecture diagrams and execution traces
- Improve parity for more Claude Code runtime patterns
- Tighten editable-vs-wheel fidelity where it adds real learning value

## Contributing

If you want to contribute, start with [`CONTRIBUTING.md`](CONTRIBUTING.md).

The short version:

- keep changes small
- keep the runtime readable
- prefer tests and docs over surface-area inflation
- optimize for clarity, not clone completeness

## License

This repository is released under the [MIT License](LICENSE).

## FAQ

### Is this a full Claude Code clone?

No. It is a focused Python learning repo that preserves the core runtime shape.

### Does it call a real LLM API?

Not today. The current backend is rule-based on purpose so the runtime can be studied and tested offline.

### Why is there a custom build backend?

Because a reliable editable install path is part of the product quality of the repository, and keeping the build backend in-repo makes that path easy to understand and verify.

### Why keep reference notes about the original TypeScript source?

Because the value of this repo is not just that it runs. It also helps you map a small Python runtime back to the original Claude Code architecture without turning this public repo into a mirror of the original source.
