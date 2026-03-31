from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Command:
    name: str
    description: str


def build_default_commands() -> list[Command]:
    return [
        Command(name="help", description="Show available learning commands."),
        Command(
            name="explain-architecture",
            description="Explain the learning version architecture mapping.",
        ),
    ]


def find_command(commands: list[Command], name: str) -> Command | None:
    for command in commands:
        if command.name == name:
            return command
    return None


def render_help(commands: list[Command]) -> str:
    lines = ["Available commands:"]
    for command in commands:
        lines.append(f"/{command.name}: {command.description}")
    return "\n".join(lines)

