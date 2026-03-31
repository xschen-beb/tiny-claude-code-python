from __future__ import annotations

import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from claude_code_python.commands import build_default_commands
from claude_code_python.tools import build_default_tools


class RegistryTests(unittest.TestCase):
    def test_default_tool_registry_contains_core_learning_tools(self) -> None:
        tools = build_default_tools()

        self.assertEqual(
            [tool.name for tool in tools],
            ["echo", "list_dir", "read_file"],
        )

    def test_default_command_registry_contains_core_learning_commands(self) -> None:
        commands = build_default_commands()

        self.assertEqual(
            sorted(command.name for command in commands),
            ["explain-architecture", "help"],
        )


if __name__ == "__main__":
    unittest.main()
