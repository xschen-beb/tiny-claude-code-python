from __future__ import annotations

import tempfile
import tomllib
import unittest
from pathlib import Path

import build_backend


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PYPROJECT_PATH = PROJECT_ROOT / "pyproject.toml"


class PackagingTests(unittest.TestCase):
    def test_build_system_uses_in_tree_backend_without_external_build_dependencies(
        self,
    ) -> None:
        pyproject = tomllib.loads(PYPROJECT_PATH.read_text(encoding="utf-8"))
        build_system = pyproject["build-system"]

        self.assertEqual(build_system["requires"], [])
        self.assertEqual(build_system["build-backend"], "build_backend")
        self.assertEqual(build_system["backend-path"], ["."])

    def test_build_backend_can_create_sdist_archive(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            filename = build_backend.build_sdist(temp_dir)
            archive_path = Path(temp_dir) / filename

            self.assertTrue(archive_path.exists())
            self.assertEqual(archive_path.suffixes[-2:], [".tar", ".gz"])


if __name__ == "__main__":
    unittest.main()
