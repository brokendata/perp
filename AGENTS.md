# perp project guidance

Preserve byte-level masks, strict potfile boundaries, offline reports, and account/status/history correlation. Keep shared parser/I/O snapshots compatible with potofgold.

Apply the Brokendata Project Build conventions when relevant. Keep the README
friendly and user-facing; see [development guidance](docs/development.md) for
packaging, tests, and release details. Do not change unrelated companion tools.
Use synthetic fixtures and preserve source data. Do not infer permission to
publish, upload findings, or run live assessments from a documentation change.

Checks: `python -B -m unittest discover -s tests -q`; build and smoke-test the installed wheel.
