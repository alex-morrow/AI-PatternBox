from __future__ import annotations

import json
import os
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Optional


CONFIG_DIR_NAME = "patternbox"
DB_FILE_NAME = "patterns.json"


def _user_config_dir() -> Path:
    base = os.environ.get("XDG_CONFIG_HOME")
    if base:
        return Path(base) / CONFIG_DIR_NAME
    home = Path.home()
    return home / ".config" / CONFIG_DIR_NAME


def _db_path() -> Path:
    return _user_config_dir() / DB_FILE_NAME


@dataclass
class Pattern:
    title: str
    body: str
    tags: List[str]


class PatternStore:
    def __init__(self, path: Optional[Path] = None) -> None:
        self._path = path or _db_path()

    @property
    def path(self) -> Path:
        return self._path

    def load(self) -> List[Pattern]:
        if not self._path.exists():
            return []
        with self._path.open("r", encoding="utf-8") as f:
            raw = json.load(f)
        patterns: List[Pattern] = []
        for item in raw:
            patterns.append(
                Pattern(
                    title=item.get("title", ""),
                    body=item.get("body", ""),
                    tags=list(item.get("tags", [])),
                )
            )
        return patterns

    def save(self, patterns: List[Pattern]) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        data = [asdict(p) for p in patterns]
        with self._path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def append(self, pattern: Pattern) -> None:
        patterns = self.load()
        patterns.append(pattern)
        self.save(patterns)
