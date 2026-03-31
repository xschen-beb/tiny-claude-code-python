from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from pathlib import Path


@dataclass(slots=True)
class ToolUseContext:
    cwd: Path
    current_date: str
    metadata: dict[str, str] = field(default_factory=dict)


def build_default_context(cwd: Path | str) -> ToolUseContext:
    path = Path(cwd).resolve()
    return ToolUseContext(
        cwd=path,
        current_date=date.today().isoformat(),
        metadata={
            "cwd": str(path),
            "current_date": date.today().isoformat(),
        },
    )

