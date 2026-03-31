from __future__ import annotations

import os
import subprocess
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class LauncherTests(unittest.TestCase):
    def test_launcher_runs_help_via_repo_root_script(self) -> None:
        launcher = PROJECT_ROOT / "claude"
        self.assertTrue(
            launcher.exists(),
            "Repo-root launcher script should exist so running `./claude` just works.",
        )
        self.assertTrue(
            os.access(launcher, os.X_OK),
            "Repo-root launcher script should be executable.",
        )

        result = subprocess.run(
            [str(launcher), "--prompt", "/help"],
            cwd=str(PROJECT_ROOT),
            capture_output=True,
            text=True,
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("Available commands:", result.stdout)
        self.assertIn("/help:", result.stdout)


if __name__ == "__main__":
    unittest.main()
