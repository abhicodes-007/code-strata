# Security

code-strata reads your source files locally and writes one HTML file. It makes no network calls
and runs no code from the scanned repo (Python is parsed with `ast`, never imported). The Go
scanner runs `go list`, which reads your module files and may consult your module cache.

The generated page embeds module names and import edges from your code. Treat it like source:
do not publish it for a private repository.

Report a vulnerability through a private GitHub security advisory on this repository, not a public
issue. Expect an acknowledgement within a week.
