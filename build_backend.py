from __future__ import annotations

import base64
import hashlib
import os
import tarfile
import zipfile
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore[no-redef]


PROJECT_ROOT = Path(__file__).resolve().parent
PYPROJECT_PATH = PROJECT_ROOT / "pyproject.toml"
PACKAGE_DIR = PROJECT_ROOT / "claude_code_python"


def _load_project_metadata() -> dict[str, object]:
    pyproject = tomllib.loads(PYPROJECT_PATH.read_text(encoding="utf-8"))
    return pyproject["project"]


def _distribution_name() -> str:
    return str(_load_project_metadata()["name"])


def _version() -> str:
    return str(_load_project_metadata()["version"])


def _summary() -> str:
    return str(_load_project_metadata().get("description", ""))


def _requires_python() -> str | None:
    value = _load_project_metadata().get("requires-python")
    return None if value is None else str(value)


def _scripts() -> dict[str, str]:
    project = _load_project_metadata()
    scripts = project.get("scripts", {})
    return {str(key): str(value) for key, value in dict(scripts).items()}


def _normalized_distribution_name() -> str:
    return _distribution_name().replace("-", "_").replace(".", "_")


def _dist_info_dirname() -> str:
    return f"{_normalized_distribution_name()}-{_version()}.dist-info"


def _wheel_filename() -> str:
    return f"{_normalized_distribution_name()}-{_version()}-py3-none-any.whl"


def _metadata_text() -> str:
    lines = [
        "Metadata-Version: 2.1",
        f"Name: {_distribution_name()}",
        f"Version: {_version()}",
    ]
    summary = _summary()
    if summary:
        lines.append(f"Summary: {summary}")
    requires_python = _requires_python()
    if requires_python:
        lines.append(f"Requires-Python: {requires_python}")
    return "\n".join(lines) + "\n"


def _wheel_text() -> str:
    return "\n".join(
        [
            "Wheel-Version: 1.0",
            "Generator: tiny-claude-code-python backend",
            "Root-Is-Purelib: true",
            "Tag: py3-none-any",
            "",
        ]
    )


def _entry_points_text() -> str:
    scripts = _scripts()
    if not scripts:
        return ""
    body = ["[console_scripts]"]
    for name, entrypoint in scripts.items():
        body.append(f"{name} = {entrypoint}")
    body.append("")
    return "\n".join(body)


def _sha256_digest(data: bytes) -> str:
    digest = hashlib.sha256(data).digest()
    return "sha256=" + base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")


def _package_files() -> list[tuple[str, bytes]]:
    files: list[tuple[str, bytes]] = []
    for path in sorted(PACKAGE_DIR.rglob("*.py")):
        relative_path = path.relative_to(PROJECT_ROOT).as_posix()
        files.append((relative_path, path.read_bytes()))
    return files


def _dist_info_files() -> list[tuple[str, bytes]]:
    dist_info = _dist_info_dirname()
    files = [
        (f"{dist_info}/METADATA", _metadata_text().encode("utf-8")),
        (f"{dist_info}/WHEEL", _wheel_text().encode("utf-8")),
    ]
    entry_points = _entry_points_text()
    if entry_points:
        files.append((f"{dist_info}/entry_points.txt", entry_points.encode("utf-8")))
    return files


def _editable_files() -> list[tuple[str, bytes]]:
    launcher_name = f"{_normalized_distribution_name()}.pth"
    return [
        (launcher_name, (str(PROJECT_ROOT) + os.linesep).encode("utf-8")),
    ]


def _sdist_members() -> list[Path]:
    members = [
        PROJECT_ROOT / "README.md",
        PROJECT_ROOT / "pyproject.toml",
        PROJECT_ROOT / "build_backend.py",
        PROJECT_ROOT / "claude",
    ]
    members.extend(sorted(PACKAGE_DIR.rglob("*.py")))
    tests_dir = PROJECT_ROOT / "tests"
    members.extend(sorted(tests_dir.rglob("*.py")))
    return [member for member in members if member.exists()]


def _record_text(files: list[tuple[str, bytes]]) -> str:
    dist_info = _dist_info_dirname()
    rows = []
    for relative_path, content in files:
        rows.append(f"{relative_path},{_sha256_digest(content)},{len(content)}")
    rows.append(f"{dist_info}/RECORD,,")
    return "\n".join(rows) + "\n"


def _write_wheel(
    wheel_directory: str,
    files: list[tuple[str, bytes]],
) -> str:
    target_dir = Path(wheel_directory)
    target_dir.mkdir(parents=True, exist_ok=True)
    wheel_path = target_dir / _wheel_filename()
    record_path = f"{_dist_info_dirname()}/RECORD"
    all_files = [*files, (record_path, _record_text(files).encode("utf-8"))]
    with zipfile.ZipFile(wheel_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for relative_path, content in all_files:
            archive.writestr(relative_path, content)
    return wheel_path.name


def _prepare_metadata(metadata_directory: str) -> str:
    dist_info_dir = Path(metadata_directory) / _dist_info_dirname()
    dist_info_dir.mkdir(parents=True, exist_ok=True)
    for relative_path, content in _dist_info_files():
        destination = Path(metadata_directory) / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)
    return dist_info_dir.name


def get_requires_for_build_wheel(config_settings=None):  # noqa: ANN001, D401
    return []


def get_requires_for_build_editable(config_settings=None):  # noqa: ANN001, D401
    return []


def prepare_metadata_for_build_wheel(  # noqa: ANN001, D401
    metadata_directory,
    config_settings=None,
):
    return _prepare_metadata(metadata_directory)


def prepare_metadata_for_build_editable(  # noqa: ANN001, D401
    metadata_directory,
    config_settings=None,
):
    return _prepare_metadata(metadata_directory)


def build_wheel(  # noqa: ANN001, D401
    wheel_directory,
    config_settings=None,
    metadata_directory=None,
):
    files = [*_package_files(), *_dist_info_files()]
    return _write_wheel(wheel_directory, files)


def build_editable(  # noqa: ANN001, D401
    wheel_directory,
    config_settings=None,
    metadata_directory=None,
):
    files = [*_editable_files(), *_dist_info_files()]
    return _write_wheel(wheel_directory, files)


def build_sdist(  # noqa: ANN001, D401
    sdist_directory,
    config_settings=None,
):
    target_dir = Path(sdist_directory)
    target_dir.mkdir(parents=True, exist_ok=True)
    archive_name = f"{_normalized_distribution_name()}-{_version()}.tar.gz"
    archive_path = target_dir / archive_name
    root_prefix = f"{_normalized_distribution_name()}-{_version()}"
    with tarfile.open(archive_path, "w:gz") as archive:
        for member in _sdist_members():
            archive.add(member, arcname=f"{root_prefix}/{member.relative_to(PROJECT_ROOT)}")
    return archive_name
