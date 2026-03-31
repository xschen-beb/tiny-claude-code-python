from __future__ import annotations

from dataclasses import dataclass, field

from .context import ToolUseContext
from .history import FileHistoryStore
from .messages import Message, QueryResult
from .query_loop import RuleBasedAssistantBackend, run_query_loop
from .tool_base import Tool


@dataclass(slots=True)
class QueryEngine:
    tools: list[Tool]
    context: ToolUseContext
    backend: RuleBasedAssistantBackend = field(default_factory=RuleBasedAssistantBackend)
    history_store: FileHistoryStore | None = None
    messages: list[Message] = field(default_factory=list)

    def submit_message(self, prompt: str) -> QueryResult:
        if self.history_store is not None:
            self.history_store.append(prompt)
        result = run_query_loop(
            prompt=prompt,
            tools=self.tools,
            context=self.context,
            backend=self.backend,
        )
        self.messages.extend(result.messages)
        return result

