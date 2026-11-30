"""Go scanner: `go list -json ./...` (needs the go toolchain). One module per package.

Module name = import path minus the main module path, dots for slashes. Test-only imports are
not included (go list keeps them in TestImports). Imports of other modules count as external.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from . import ScanResult, excluded


def parse(listing: str, repo: str, exclude: list[str]) -> ScanResult:
    decoder, pos, pkgs = json.JSONDecoder(), 0, []
    while pos < len(listing):
        while pos < len(listing) and listing[pos].isspace():
            pos += 1
        if pos >= len(listing):
            break
        obj, pos = decoder.raw_decode(listing, pos)
        pkgs.append(obj)
    result = ScanResult()
    if not pkgs:
        return result
    mod = pkgs[0].get("Module", {}).get("Path", "")

    def name(path: str) -> str:
        rel = path[len(mod) :].strip("/") or mod.rsplit("/", 1)[-1]
        return rel.replace("/", ".")

    names = {p["ImportPath"]: name(p["ImportPath"]) for p in pkgs}
    for p in pkgs:
        if excluded(Path(*names[p["ImportPath"]].split(".")), exclude):
            del names[p["ImportPath"]]
    for p in pkgs:
        src = names.get(p["ImportPath"])
        if src is None:
            continue
        edges: set[str] = set()
        for imp in p.get("Imports") or []:
            if imp in names:
                if names[imp] != src:
                    edges.add(names[imp])
            elif imp == mod or imp.startswith(mod + "/"):
                result.miss(src, imp)  # first-party but filtered out (e.g. excluded dir)
            else:
                result.external += 1
        result.modules[src] = {"repo": repo, "imports": sorted(edges)}
    return result


def scan(root: Path, exclude: list[str], roots: list[str], aliases: dict[str, str]) -> ScanResult:
    try:
        proc = subprocess.run(
            ["go", "list", "-json", "./..."], cwd=root, capture_output=True, text=True, check=True
        )
    except FileNotFoundError:
        raise SystemExit("go scanner needs the `go` toolchain on PATH") from None
    except subprocess.CalledProcessError as e:
        raise SystemExit(f"`go list` failed in {root}:\n{e.stderr}") from None
    return parse(proc.stdout, root.name, exclude)
