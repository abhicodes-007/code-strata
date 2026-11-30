"""Pluggable scanners. A scanner returns the neutral shape: {module: {repo, imports[]}} + counts.

Add one by writing ``scan(root, exclude, roots, aliases) -> ScanResult`` and registering it below.
"""

from __future__ import annotations

import fnmatch
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ScanResult:
    modules: dict[str, dict] = field(default_factory=dict)  # module -> {"repo", "imports"}
    external: int = 0  # imports of third-party / stdlib code (not drawn)
    unresolved: int = 0  # imports that look first-party but matched no module
    unresolved_examples: list[str] = field(default_factory=list)

    def miss(self, importer: str, target: str) -> None:
        self.unresolved += 1
        if len(self.unresolved_examples) < 10:
            self.unresolved_examples.append(f"{importer} -> {target}")


def excluded(rel: Path, patterns: list[str]) -> bool:
    posix = rel.as_posix()
    return any(
        fnmatch.fnmatch(posix, p) or any(fnmatch.fnmatch(part, p) for part in rel.parts)
        for p in patterns
    )


def iter_files(root: Path, suffixes: tuple[str, ...], exclude: list[str]) -> Iterator[Path]:
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix in suffixes and not excluded(path.relative_to(root), exclude):
            yield path


def detect(root: Path) -> str:
    if (root / "go.mod").exists():
        return "go"
    if (root / "package.json").exists() or (root / "tsconfig.json").exists():
        return "js"
    return "python"


def get(language: str):
    from . import golang, javascript, python

    table = {"python": python, "js": javascript, "go": golang}
    if language not in table:
        raise SystemExit(f"unknown language {language!r}; choose one of {sorted(table)}")
    return table[language].scan
