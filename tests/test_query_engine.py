from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from claude_code_python.context import build_default_context
from claude_code_python.query_engine import QueryEngine
from claude_code_python.query_loop import AssistantPlan, PlannedToolCall, RuleBasedAssistantBackend
from claude_code_python.tools import build_default_tools


class QueryEngineTests(unittest.TestCase):
    def test_query_engine_runs_tool_loop_and_returns_summary(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            cwd = Path(temp_dir)
            (cwd / "alpha.txt").write_text("alpha\n", encoding="utf-8")
            (cwd / "beta.txt").write_text("beta\n", encoding="utf-8")

            engine = QueryEngine(
                tools=build_default_tools(),
                context=build_default_context(cwd=cwd),
            )

            result = engine.submit_message("list files in current directory")

            self.assertEqual(result.final_message.role, "assistant")
            self.assertIn("alpha.txt", result.final_message.content)
            self.assertIn("beta.txt", result.final_message.content)
            self.assertTrue(
                any(message.role == "tool_result" for message in result.messages)
            )

    def test_missing_tool_plan_logs_tool_use_and_error(self) -> None:
        class MissingToolBackend(RuleBasedAssistantBackend):
            def plan(self, prompt: str) -> AssistantPlan:
                return AssistantPlan(
                    tool_calls=[
                        PlannedToolCall(tool_name="missing_tool", tool_input={"path": "."})
                    ]
                )

        with tempfile.TemporaryDirectory() as temp_dir:
            engine = QueryEngine(
                tools=build_default_tools(),
                context=build_default_context(cwd=Path(temp_dir)),
                backend=MissingToolBackend(),
            )

            result = engine.submit_message("ask for a missing tool")

        self.assertTrue(
            any(
                message.role == "tool_use" and message.name == "missing_tool"
                for message in result.messages
            )
        )
        self.assertTrue(
            any(
                message.role == "tool_result"
                and message.name == "missing_tool"
                and "Unknown tool" in message.content
                for message in result.messages
            )
        )


if __name__ == "__main__":
    unittest.main()
