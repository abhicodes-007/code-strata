# Contributing

- Python 3.11+, standard library only. Do not add a runtime dependency.
- `python -m unittest discover -s tests` must pass. The golden test pins the counts of
  `examples/sample`; if you change the sample or a scanner, update the numbers on purpose.
- A new scanner is one file in `code_strata/scanners/` returning the neutral shape
  (`{module: {repo, imports[]}}`) plus external and unresolved counts, registered in `get()`.
- Page changes: rebuild the demo (`python -m code_strata build examples/sample --out docs/demo.html`)
  and run `node tools/capture.mjs docs/demo.html docs/img`; it clicks through the page and fails
  if a check breaks.
- Demos and screenshots must come from `examples/sample` only, never from a real codebase.
