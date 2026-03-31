from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class FileHistoryStore:
    path: Path

    def append(self, prompt: str) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"prompt": prompt}, ensure_ascii=True) + "\n")

    def read_all(self) -> list[str]:
        if not self.path.exists():
            return []
        entries: list[str] = []
        with self.path.open("r", encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                entries.append(json.loads(line)["prompt"])
        return entries

