from __future__ import annotations

from pathlib import Path

from .context import ToolUseContext
from .tool_base import Tool, build_tool


def _run_echo(_: ToolUseContext, tool_input: dict[str, str]) -> str:
    return tool_input.get("text", "")


def _run_list_dir(context: ToolUseContext, tool_input: dict[str, str]) -> str:
    target = tool_input.get("path", ".")
    directory = (context.cwd / target).resolve() if target != "." else context.cwd
    if not directory.exists():
        return f"Directory not found: {directory}"
    if not directory.is_dir():
        return f"Not a directory: {directory}"
    entries = sorted(item.name for item in directory.iterdir())
    return "\n".join(entries) if entries else "(empty)"


def _run_read_file(context: ToolUseContext, tool_input: dict[str, str]) -> str:
    raw_path = tool_input.get("path", "")
    file_path = (context.cwd / raw_path).resolve() if not Path(raw_path).is_absolute() else Path(raw_path)
    if not file_path.exists():
        return f"File not found: {file_path}"
    if not file_path.is_file():
        return f"Not a file: {file_path}"
    return file_path.read_text(encoding="utf-8")


def build_default_tools() -> list[Tool]:
    return [
        build_tool(
            name="echo",
            description="Return the provided text.",
            runner=_run_echo,
        ),
        build_tool(
            name="list_dir",
            description="List files in a directory.",
            runner=_run_list_dir,
        ),
        build_tool(
            name="read_file",
            description="Read a text file.",
            runner=_run_read_file,
        ),
    ]


def find_tool_by_name(tools: list[Tool], name: str) -> Tool | None:
    for tool in tools:
        if tool.name == name:
            return tool
    return None

