from __future__ import annotations

import subprocess
import tempfile
import unittest
import venv
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class EditableInstallTests(unittest.TestCase):
    @staticmethod
    def _scripts_dir(venv_dir: Path) -> Path:
        return venv_dir / ("Scripts" if Path.cwd().drive else "bin")

    def test_project_supports_offline_editable_install(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            venv_dir = Path(temp_dir) / "venv"
            builder = venv.EnvBuilder(with_pip=True)
            builder.create(venv_dir)

            scripts_dir = self._scripts_dir(venv_dir)
            python_executable = scripts_dir / "python"

            install_result = subprocess.run(
                [str(python_executable), "-m", "pip", "install", "-e", str(PROJECT_ROOT)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(
                install_result.returncode,
                0,
                msg=install_result.stdout + "\n" + install_result.stderr,
            )

            run_result = subprocess.run(
                [
                    str(python_executable),
                    "-m",
                    "claude_code_python",
                    "--prompt",
                    "/help",
                ],
                cwd=str(PROJECT_ROOT),
                capture_output=True,
                text=True,
            )
            self.assertEqual(
                run_result.returncode,
                0,
                msg=run_result.stdout + "\n" + run_result.stderr,
            )
            self.assertIn("Available commands:", run_result.stdout)

            cli_stems = ["tiny-claude-code-python", "claude-code-python"]
            cli_suffix = ".exe" if Path.cwd().drive else ""

            for cli_stem in cli_stems:
                cli_executable = scripts_dir / f"{cli_stem}{cli_suffix}"
                self.assertTrue(cli_executable.exists(), msg=f"Missing CLI: {cli_stem}")

                cli_result = subprocess.run(
                    [str(cli_executable), "--prompt", "/help"],
                    cwd=str(PROJECT_ROOT),
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(
                    cli_result.returncode,
                    0,
                    msg=cli_result.stdout + "\n" + cli_result.stderr,
                )
                self.assertIn("Available commands:", cli_result.stdout)


if __name__ == "__main__":
    unittest.main()
