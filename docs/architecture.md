# Architecture

Tiny Claude Code Python is a deliberately small Python CLI that preserves the core runtime shape of Claude Code without trying to reproduce the full product surface.

The project is organized around one primary flow:

```text
CLI entry
  -> command registry
  -> tool registry
  -> QueryEngine
  -> query loop
  -> tool execution
  -> assistant summary
```

## Runtime Flow

### 1. CLI Entry

- [`claude`](../claude) provides the repo-root launcher.
- [`claude_code_python/__main__.py`](../claude_code_python/__main__.py) supports `python -m claude_code_python`.
- [`claude_code_python/main.py`](../claude_code_python/main.py) parses CLI arguments and dispatches into the runtime.

The CLI layer is intentionally thin. Its job is to normalize invocation, not to hold product logic.

### 2. Registries

- [`claude_code_python/commands.py`](../claude_code_python/commands.py) declares user-facing commands.
- [`claude_code_python/tool_base.py`](../claude_code_python/tool_base.py) defines the tool contract.
- [`claude_code_python/tools.py`](../claude_code_python/tools.py) registers concrete tools.

This mirrors the way the original Claude Code source separates “how users enter the system” from “what the runtime can execute”.

### 3. Session Control

- [`claude_code_python/query_engine.py`](../claude_code_python/query_engine.py) owns conversation state and history integration.

`QueryEngine` is the session-level controller. It receives a prompt, appends it to history when configured, and delegates the turn execution to the query loop.

### 4. Turn Execution

- [`claude_code_python/query_loop.py`](../claude_code_python/query_loop.py) is the turn-level engine.

This file is the best place to understand the project. It:

1. turns a prompt into a plan
2. emits tool-use messages
3. runs the requested tools
4. records tool-result messages
5. synthesizes the final assistant response

That separation keeps session state out of the turn executor and keeps turn logic out of the CLI.

## Supporting Components

### Context

- [`claude_code_python/context.py`](../claude_code_python/context.py)

This file builds the runtime context used by tools and the query loop. In the learning version, context is intentionally small: current working directory, current date, and minimal metadata.

### History

- [`claude_code_python/history.py`](../claude_code_python/history.py)

History is modeled as a simple JSONL store. The purpose here is not feature completeness; it is to show where persistent prompt/session state belongs in the architecture.

### Messages

- [`claude_code_python/messages.py`](../claude_code_python/messages.py)

This file defines the shared message/result shape so the rest of the runtime speaks a common language.

## Packaging and Installation

- [`build_backend.py`](../build_backend.py) provides a tiny in-repo build backend.
- [`pyproject.toml`](../pyproject.toml) points packaging at that backend.

This is a deliberate design choice: the repo supports dependency-light editable install for learning and testing without hiding packaging behavior behind a larger external backend.

## What This Project Does Not Try to Be

This project does not attempt to replicate:

- MCP
- plugins
- remote/bridge features
- the Ink/React terminal UI
- policy/telemetry infrastructure
- full multi-agent orchestration

Those are intentionally excluded so the core runtime stays readable.
