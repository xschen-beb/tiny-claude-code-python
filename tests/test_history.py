from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from claude_code_python.history import FileHistoryStore


class HistoryStoreTests(unittest.TestCase):
    def test_history_store_appends_and_reads_entries(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            store = FileHistoryStore(Path(temp_dir) / "history.jsonl")

            store.append("first prompt")
            store.append("second prompt")

            self.assertEqual(store.read_all(), ["first prompt", "second prompt"])


if __name__ == "__main__":
    unittest.main()
