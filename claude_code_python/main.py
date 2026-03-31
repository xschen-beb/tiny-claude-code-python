from __future__ import annotations

import argparse
from pathlib import Path

from .commands import build_default_commands, find_command, render_help
from .context import build_default_context
from .query_engine import QueryEngine
from .tools import build_default_tools


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Learning-oriented Python rewrite of core Claude Code architecture."
    )
    parser.add_argument("--prompt", help="Prompt to send into the minimal query engine.")
    parser.add_argument(
        "--cwd",
        default=".",
        help="Working directory used by the learning tools.",
    )
    return parser


def run_cli(prompt: str, cwd: Path) -> str:
    commands = build_default_commands()
    if prompt.startswith("/"):
        command_name = prompt[1:].strip()
        command = find_command(commands, command_name)
        if command_name == "help":
            return render_help(commands)
        if command_name == "explain-architecture":
            return (
                "Flow: main -> commands/tools registry -> QueryEngine -> "
                "query loop -> tool execution -> assistant summary."
            )
        if command is None:
            return f"Unknown command: /{command_name}"

    engine = QueryEngine(
        tools=build_default_tools(),
        context=build_default_context(cwd=cwd),
    )
    return engine.submit_message(prompt).final_message.content


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    prompt = args.prompt or "/help"
    print(run_cli(prompt=prompt, cwd=Path(args.cwd)))


if __name__ == "__main__":
    main()
