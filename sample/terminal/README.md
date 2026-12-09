# Synthetic terminal demonstration

`recovery.potfile` reuses the five invented recoveries in the
[account-risk sample](../account-risk/README.md). It contains four NTLM records
and a deliberately synthetic LM-half key; no real account data is used.

```bash
python3 perp.py ./sample/terminal/recovery.potfile --format hashcat --output-root ./reports
```

Expect five records and five distinct passwords. Without an inventory or explicit
type declaration, bare digests remain ambiguous. This sample demonstrates
reporting and terminal presentation, not account recovery rates.

Rebuild the README logo, GIF, and asciicast with
`python3 scripts/build_terminal_demo.py` (Pillow is a development-only dependency).
The replay is paced for readability and uses neutral result paths.
