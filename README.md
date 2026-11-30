# code-strata

**See your architecture's layers, and where imports break them. One HTML file, no dependencies.**

![Rings view of the sample repo: five layers, nine red imports running the wrong way](docs/img/hero.png)

code-strata scans your imports, places every module in a layer you define, and draws one
self-contained page showing which imports go against your layer rules. Live demo output from the
bundled sample: [docs/demo.html](docs/demo.html) (download and open it).

## Why

Most architecture rules ("the domain never imports the database") live in a wiki and rot. This
makes them visible and countable: one number (imports that break the rules), where they are, and
a rule editor that shows what the number would be if you allowed or forbade a layer pair.

## 30-second quickstart

Python 3.11+, standard library only.

```sh
git clone https://github.com/rivusglobal/code-strata && cd code-strata
python -m code_strata init  /path/to/your/repo      # drafts layers.json from top-level folders
python -m code_strata build /path/to/your/repo --out strata.html
open strata.html
```

(`pip install .` also gives a `code-strata` command.) Edit the drafted `layers.json`: put the
bands in order (top = entry points, bottom = foundations) and adjust the allow matrix. Try it
on the sample first: `python -m code_strata build examples/sample`.

## What you get

| | |
|---|---|
| **Rings** (opens first) | Layers as a 3D stack of rings; imports as arcs, rule breaks in red. Drag to rotate, hover a dot to trace its imports. |
| **Layers** | The same graph as rows of components. Click a layer pair to isolate its breaks. |
| **Rules** | The allow matrix, editable live. Every count and both views update; **Copy rules as JSON** gives you the edited matrix to paste back into `layers.json`. |
| **Trace breaks** | Steps through the worst rule breaks one at a time, with example module-to-module imports. |

![Rules panel](docs/img/rules.png)
![Layers view](docs/img/layers.png)

## How it works

1. A **scanner** turns source into a neutral graph, `modules.json`:
   `{"modules": {"pkg.mod": {"repo": "...", "imports": ["pkg.other"]}}, "unresolved": 1, ...}`.
   Python uses `ast`; JS/TS uses regexes; Go uses `go list -json`.
2. **Placement** assigns each module to a band by the first matching prefix rule in `layers.json`.
   A module that matches no rule is an error, never a default.
3. Every import between different bands is checked against the **allow matrix**; those not allowed
   are the breaks. Same-band imports are always allowed.

Config reference: [docs/config.md](docs/config.md). Any tool can produce `modules.json`; pass it
with `build --modules modules.json`.

## Limits (read before trusting a number)

Static scanning sees written imports only. It misses dependency injection, reflection and string
lookups, runtime plugin loading, and calls across services or processes. The page shows an
**unresolved imports** count (imports that look first-party but match no module) so a weak scan
is visible; external (third-party/stdlib) imports are counted in the scan summary and not drawn.
Also:

- Python: `if TYPE_CHECKING:` imports are skipped; imports inside functions count.
- JS/TS: regex-based, not a parser. Commented-out imports on whole lines are ignored; tsconfig
  `paths` are not read (declare them under `aliases`).
- Go: needs the `go` toolchain; test-only imports are not counted.
- `init` is a guess from folder names and import direction. Treat the draft as a starting point.

## Privacy

Everything runs locally. Source is read from disk, nothing is uploaded, and the page makes no
network requests. The page does contain your module names, so do not publish it for a private repo.

## Claude Code

`skills/code-strata/SKILL.md` is a Claude Code skill; `.claude-plugin/plugin.json` lets you add
this repo as a plugin so the agent can run init/build for you.

## License

MIT, see [LICENSE](LICENSE).
