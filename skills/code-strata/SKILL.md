---
name: code-strata
description: Draw a code base as layers and show every import that breaks a layer rule, as one self-contained HTML page. Use when asked to map imports to a target architecture, find layer violations, or visualise module dependencies in a Python, JS/TS or Go repo.
---

# code-strata

Run from a checkout of code-strata (Python 3.11+, no dependencies):

1. `python -m code_strata init <repo>` drafts `<repo>/layers.json` from the top-level folders.
   Read it with the user: confirm band order (top = entry, bottom = foundation) and the allow matrix.
2. `python -m code_strata build <repo> --out strata.html` scans, places and writes the page.
   Read the `scan:` line: a large unresolved count or zero internal imports means a weak scan
   (check `roots`, `language`, `exclude`).
3. Report the break count and the worst band pairs. Static scanning misses dependency injection,
   reflection, runtime plugin loading and cross-service calls; say so.

Config reference: `docs/config.md`. Never claim the layering is "clean" from a count of zero without
checking the unresolved count.
