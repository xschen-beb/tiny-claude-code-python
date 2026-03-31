# Mapping From Claude Code

This repo keeps the runtime ideas from Claude Code while shrinking the implementation to something a single reader can understand quickly.

## Core Mapping

| Original Claude Code | Tiny Python Repo | Why It Matters |
| --- | --- | --- |
| `main.tsx` | `claude_code_python/main.py` | CLI startup and dispatch |
| `commands.ts` | `claude_code_python/commands.py` | user command registry |
| `Tool.ts` | `claude_code_python/tool_base.py` | tool contract and execution shape |
| `tools.ts` | `claude_code_python/tools.py` | concrete tool registry |
| `QueryEngine.ts` | `claude_code_python/query_engine.py` | session-level control |
| `query.ts` | `claude_code_python/query_loop.py` | turn-level runtime loop |
| `context.ts` | `claude_code_python/context.py` | system/runtime context |
| `history.ts` | `claude_code_python/history.py` | persistent prompt history |

## What Was Preserved

- CLI entry flow
- registry-driven architecture
- separation between session control and turn execution
- tool-use / tool-result message flow
- context and history as supporting subsystems

## What Was Removed

- complex UI layers
- MCP integration
- plugin system
- remote / bridge support
- policy and telemetry systems
- most feature flags
- deep product-specific settings logic

## Why This Mapping Works

The point of this repo is not feature equivalence. The point is conceptual equivalence at the architecture level.

If you understand this Python mapping, you can read the original TypeScript source with far less friction.

## Reference Source

This public repository keeps the mapping and file-name references, but it does not republish raw Claude Code source snapshots.

See [`docs/reference/README.md`](reference/README.md) for the reference note.
