# Potofgold → perp

**potofgold cleans and consolidates files. perp analyses and reports on them.**
They run independently with Python 3.10+ and do not import each other's code.
The companion project can live in a sibling `potofgold` directory.

## Clean, then report

```bash
python3 ../potofgold/potofgold.py ./inputs --format hashcat --output-root ./cleaned
python3 ./perp.py --potofgold-run ./cleaned/results-TIMESTAMP --excel
```

Use `--format hashcat` only for genuine Hashcat potfiles. The default conservative
parser rejects ambiguous layouts. A known custom layout can use
`--separator` and `--password-field` in potofgold; the handoff carries those settings.
Review `rejected.jsonl` and conflicting-hash counts before relying on the results.
Use potofgold `--strict` to stop instead of quarantining malformed records.

The default handoff reports **distinct potfile entries**, preserving hash type
information. Original duplicate frequencies have been removed. To analyse each
distinct password once, including those supplied through potofgold `--wordlist`:

```bash
python3 ./perp.py --potofgold-run ./cleaned/results-TIMESTAMP --potofgold-view passwords
```

This uses a lossless hex wordlist. Hash types are unavailable in password-only
mode. For account recovery rates, also supply a complete `--inventory` baseline;
deduplicated input counts are not account counts.

## Normalize copies when necessary

```bash
python3 ../potofgold/potofgold.py ./old.potfile --normalize --output-root ./normalized
python3 ../potofgold/potofgold.py ./normalized/results-TIMESTAMP/normalized --format hashcat --output-root ./cleaned
```

Normalization writes copies and a `normalization.json` audit. BOM-marked UTF-16/32
and UTF-8 are recognized; other input stays byte-preserving unless an explicit
`--input-encoding`, such as `cp1252` or `utf-16le`, is supplied. No encoding is
guessed for BOM-less files. Explicit transcoding changes literal non-ASCII bytes
to UTF-8. It leaves ASCII `$HEX[...]` representations unchanged.

LF and CRLF are record endings. Bare CR stays password data unless
`--cr-is-newline` is explicitly selected. Use `--line-endings crlf` or `preserve`
when required. Arbitrary password bytes and `$HEX[]` records are supported;
binary databases, archives, and executables are not input formats.

perp and potofgold reject BOM-marked UTF-16/32 in ordinary byte-oriented parsing.
Inventory and directory CSV imports need UTF-8 text; normalize copies first.

## File contract

Potofgold 1.0 writes `export.json` with schema `potofgold.export.v1`, parser
revision, dialect, separator, password field, counts, and relative output paths
with SHA-256 digests. perp checks the selected artifact's digest, rejects paths
outside the run directory, and imports without executing companion code.
Checksums detect accidental changes; the manifest is not signed.

Do not override format or boundary settings alongside `--potofgold-run`.
Older runs without a manifest can still supply `merged.potfile` directly with
explicit parsing options. Normalization-only runs must be merged/extracted before
they can be imported using `--potofgold-run`.

Both projects carry matching snapshots of `potfile_parser.py` and `potfile_io.py`.
When changing these modules, update both projects and run both test suites.
Neither project requires the other to be installed.
