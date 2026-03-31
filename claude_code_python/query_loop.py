from __future__ import annotations

from dataclasses import dataclass

from .context import ToolUseContext
from .messages import Message, QueryResult
from .tool_base import Tool
from .tools import find_tool_by_name


@dataclass(slots=True)
class PlannedToolCall:
    tool_name: str
    tool_input: dict[str, str]


@dataclass(slots=True)
class AssistantPlan:
    tool_calls: list[PlannedToolCall]
    direct_response: str | None = None


class RuleBasedAssistantBackend:
    def plan(self, prompt: str) -> AssistantPlan:
        normalized = prompt.strip().lower()
        if "list files" in normalized or "list directory" in normalized:
            return AssistantPlan(tool_calls=[PlannedToolCall("list_dir", {"path": "."})])
        if normalized.startswith("read file "):
            path = prompt.strip()[len("read file ") :].strip()
            return AssistantPlan(tool_calls=[PlannedToolCall("read_file", {"path": path})])
        if normalized.startswith("echo "):
            return AssistantPlan(tool_calls=[PlannedToolCall("echo", {"text": prompt[5:]})])
        return AssistantPlan(tool_calls=[], direct_response="No tool required for this prompt.")

    def summarize(
        self,
        prompt: str,
        tool_messages: list[Message],
        context: ToolUseContext,
    ) -> str:
        normalized = prompt.strip().lower()
        if "list files" in normalized or "list directory" in normalized:
            result = tool_messages[-1].content if tool_messages else "(no result)"
            return f"Files in {context.cwd}:\n{result}"
        if normalized.startswith("read file "):
            result = tool_messages[-1].content if tool_messages else "(no result)"
            return f"File contents:\n{result}"
        if normalized.startswith("echo "):
            return tool_messages[-1].content if tool_messages else ""
        return "No action taken."


def run_query_loop(
    prompt: str,
    tools: list[Tool],
    context: ToolUseContext,
    backend: RuleBasedAssistantBackend | None = None,
) -> QueryResult:
    assistant_backend = backend or RuleBasedAssistantBackend()
    messages: list[Message] = [Message(role="user", content=prompt)]
    plan = assistant_backend.plan(prompt)

    if plan.direct_response is not None and not plan.tool_calls:
        final_message = Message(role="assistant", content=plan.direct_response)
        messages.append(final_message)
        return QueryResult(messages=messages, final_message=final_message)

    tool_results: list[Message] = []
    for tool_call in plan.tool_calls:
        messages.append(
            Message(
                role="tool_use",
                name=tool_call.tool_name,
                content=f"{tool_call.tool_name}({tool_call.tool_input})",
                payload=tool_call.tool_input,
            )
        )
        tool = find_tool_by_name(tools, tool_call.tool_name)
        if tool is None:
            tool_result = Message(
                role="tool_result",
                name=tool_call.tool_name,
                content=f"Unknown tool: {tool_call.tool_name}",
            )
            messages.append(tool_result)
            tool_results.append(tool_result)
            continue

        tool_result = Message(
            role="tool_result",
            name=tool.name,
            content=tool.run(context, tool_call.tool_input),
        )
        messages.append(tool_result)
        tool_results.append(tool_result)

    final_message = Message(
        role="assistant",
        content=assistant_backend.summarize(prompt, tool_results, context),
    )
    messages.append(final_message)
    return QueryResult(messages=messages, final_message=final_message)
