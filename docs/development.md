# Developing perp

## Environment and checks

Use a development virtual environment. Install the local project with
`python -m pip install -e '.[dev,excel]'`, then run
`python -B -m unittest discover -s tests -q`.

The runtime and build metadata share `_version.py`. Direct `python perp.py`
usage remains supported; wheels install a `perp` package and console command.
Imports stay within that package when installed, so potofgold can coexist in the
same environment. Dashboard templates, scripts, styles, and the mask logo ship
inside the wheel; verify report generation outside the checkout.

## Media and project conventions

`python scripts/build_terminal_demo.py` rebuilds the logo, GIF, and asciicast
from `web/logo.txt` and the reviewed synthetic terminal fixture. Pillow is a
development-only dependency. Replay pacing and neutral paths are intentional.

See [shared project guidance](PROJECT_GUIDELINES.md) for README info bars,
user-facing copy, branding, and future project conventions.

## Packages and release checks

Run `python -m build` to build a wheel and source distribution. Inspect both,
install the wheel into a clean environment, and run help/version, the banner,
and a small report from outside the source checkout. Exercise Excel and the
potofgold manifest handoff when those paths change.

`MANIFEST.in` is an explicit source allowlist. `scripts/prepare_release.py`
builds the source ZIP, checksums, and shared skill bundle. Keep its file list
and the source manifest in sync when adding distributable files. Never include
real inventories, potfiles, results, environments, or expanded wordlists.

Published release assets are immutable review records: use a new output folder
for development builds and choose a new release version when publishing changes.
