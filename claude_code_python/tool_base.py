from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from .context import ToolUseContext


class ToolRunner(Protocol):
    def __call__(self, context: ToolUseContext, tool_input: dict[str, str]) -> str:
        ...


@dataclass(slots=True)
class Tool:
    name: str
    description: str
    runner: ToolRunner
    concurrency_safe: bool = True

    def run(self, context: ToolUseContext, tool_input: dict[str, str]) -> str:
        return self.runner(context, tool_input)

    def is_concurrency_safe(self) -> bool:
        return self.concurrency_safe


def build_tool(
    *,
    name: str,
    description: str,
    runner: ToolRunner,
    concurrency_safe: bool = True,
) -> Tool:
    return Tool(
        name=name,
        description=description,
        runner=runner,
        concurrency_safe=concurrency_safe,
    )

