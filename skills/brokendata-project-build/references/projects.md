# Project profiles

Baseline inspected 2026-12-09. Re-read each project's live metadata before work;
versions and capabilities below are context, not permanent constraints. This
catalogue can grow as the owner identifies more tools.

| Project | Profile and source | Preserve |
| --- | --- | --- |
| [perp](https://github.com/brokendata/perp) | Offline password reporting; Python CLI and optional Excel; `perp.py`, `web/logo.txt`, `scripts/prepare_release.py`. | Ordered byte masks, strict potfile boundaries, status/history-aware NT verification, standalone HTML, local AttackForge drafts. The current mask logo spells P/E/R/P using `?u`/`?l`/`?d`/`?s`. |
| [potofgold](https://github.com/brokendata/potofgold) | Independent cleanup/normalization CLI; Python standard library; `potofgold.py`, `terminal_ui.py`, `normalize_inputs.py`. | Read-only sources, disk-backed deduplication, lossless hex passwords, explicit normalization, `export.json` handoff; synthetic perp sample. |
| [tool2attackforge](https://github.com/brokendata/tool2attackforge) | Packaged converter family; shared Python service, CLI entry points, schemas, skills/MCP adapters, per-format guides. | Native input contracts; distinctions between observations, heuristic priority and CVSS; pure API/JSON output. Its declared Python minimum differs from perp/potofgold: inspect the current package metadata rather than copying it. |
| [cdescan](https://github.com/brokendata/cdescan) | Scanner orchestration CLI with external tools and resumable runs; Linux/macOS. | Saved scope, backend-specific settings, checkpoint/evidence hashes, genuine coverage limitations, upstream notices. Existing HTML uses CDNs; do not claim offline parity with perp. |
| Playlist Doctor | Local `playlist-doctor` checkout, Python/CustomTkinter GUI; `pyproject.toml`, `src/playlist_doctor`, README. No public GitHub URL established here. | Approved replacements only; unresolved candidates remain unchanged; write repaired copies. Apply GUI conventions rather than requiring CLI banners. |

perp and potofgold maintain matching `potfile_parser.py` and `potfile_io.py`
snapshots. Keep these in sync when modifying their shared input contract. Their
terminal presentation modules are currently separate implementations, not a
shared installed dependency.

Do not add private project names, assessment paths, customer samples, or installed
credentials to a public copy of this catalogue. For a new tool, add its verified
source, interface profile, and non-obvious invariants only when useful.
