"""JS/TS scanner (regex, basic). Relative imports and configured aliases only.

Misses: tsconfig `paths` (declare them under "aliases" in layers.json), computed requires, and
anything a bundler resolves by convention. Module name = file path without extension, dots for slashes.
"""

from __future__ import annotations

import re
from pathlib import Path

from . import ScanResult, iter_files

SUFFIXES = (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".mts", ".cts")
SPEC = re.compile(
    r"""(?:\bimport\s+(?:[^'"()]*?\bfrom\s*)?|\bexport\s+[^'"()]*?\bfrom\s*|\brequire\s*\(\s*|\bimport\s*\(\s*)(['"])([^'"\n]+)\1"""
)
BLOCK = re.compile(r"/\*.*?\*/", re.S)
LINE = re.compile(r"^\s*//.*$", re.M)


def _name(path: Path, base: Path) -> str:
    parts = list(path.relative_to(base).with_suffix("").parts)
    if parts[-1] == "index" and len(parts) > 1:
        parts.pop()
    return ".".join(p.replace(".", "_") for p in parts)


def specifiers(source: str) -> list[str]:
    return [m.group(2) for m in SPEC.finditer(LINE.sub("", BLOCK.sub("", source)))]


def scan(root: Path, exclude: list[str], roots: list[str], aliases: dict[str, str]) -> ScanResult:
    by_path: dict[Path, str] = {}
    for r in roots:
        base = (root / r).resolve()
        for path in iter_files(base, SUFFIXES, exclude):
            by_path[path.resolve()] = _name(path, base)
    result = ScanResult()
    for path, module in sorted(by_path.items(), key=lambda kv: kv[1]):
        edges: set[str] = set()
        for spec in specifiers(path.read_text(encoding="utf-8", errors="replace")):
            alias = next((a for a in aliases if spec.startswith(a)), None)
            if spec.startswith("."):
                target = (path.parent / spec).resolve()
            elif alias:
                target = (root / aliases[alias] / spec[len(alias) :]).resolve()
            else:
                result.external += 1
                continue
            hit = next(
                (
                    c
                    for c in [target, *(Path(f"{target}{s}") for s in SUFFIXES), *(target / f"index{s}" for s in SUFFIXES)]
                    if c in by_path
                ),
                None,
            )
            if hit is None:
                result.miss(module, spec)
            elif by_path[hit] != module:
                edges.add(by_path[hit])
        result.modules[module] = {"repo": root.name, "imports": sorted(edges)}
    return result
