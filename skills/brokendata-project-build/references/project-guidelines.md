# Shared project conventions

These are Brokendata defaults for new tools and relevant changes to existing
tools. Preserve an established contract when changing it would be incompatible;
document a deliberate exception instead of silently imposing a new convention.

## Identity and documentation

- Keep a stable project name, version source, logo, and short purpose statement.
  Put the real logo asset near the top of the README with meaningful alt text;
  do not rely on an emoji font for essential branding. CLI art should reflect
  that identity and remain legible as plain ASCII in a narrow terminal.
- Follow the [README style](readme-style.md): a compact info bar below the logo,
  friendly copy focused on what people can do, and detailed build instructions
  in contributor documentation. Keep badges factual and useful.
- Keep the main README useful on the GitHub landing page: purpose, quick start,
  install, clearly listed options, real preview, and a short release summary.
  Use relevant icons sparingly. Move detailed format/integration instructions
  into linked guides. Omit internal cleanup commentary and release-planning prose.
- Link companion tools and explain what each one does. Show runnable commands
  using files actually supplied or explicitly obtained separately. Do not bundle
  large external wordlists; link the authoritative source.
- Summarize user-visible changes in a newest-first changelog. Keep history and
  credits accurate; preserve upstream notices. Do not select a license for the
  owner or imply rights that have not been granted.

## Runtime and installation

- Use `pyproject.toml` by default for new Python tools. Put project metadata,
  the Python requirement, dependencies, and real entry points there; keep the
  running version and packaging metadata consistent. Follow the
  [packaging guide](python-packaging.md) for existing scripts and GUI projects.
- Inspect each project's runtime declaration; do not make every tool use the
  same Python minimum or add a PowerShell launcher to a working Python tool.
  State the platforms actually supported. Linux-only external dependencies do
  not become Windows-compatible just because Python itself is portable.
- Prefer apt for available packages in Kali/Debian's managed Python environment.
  Use a virtual environment for imported Python libraries and development tools;
  use pipx for an installable CLI application. Do not use pipx to install a
  library needed by another interpreter, or bypass managed-Python protections.
- Keep optional Excel, demo-rendering, GUI, and development dependencies separate
  from a standard-library runtime where the project already supports that model.
  Packaged projects should declare and test their actual entry points/resources.

## CLI and agent interfaces

- Keep `--help` and `--version` fast and free of automatic artwork. Show the
  installed/running version from the real version source. When introducing
  branding, support `--banner` for explicit inspection and `--no-banner` to hide
  automatic art. Preserve older compatible flags and result formats.
- Use stderr for automatic branding, human progress, warnings, and diagnostics.
  Keep stdout's documented output contract intact. Redirected/piped runs should
  be plain and line-oriented, without artwork, ANSI codes, or live redraws.
- Support `--no-colour` and its `--no-color` alias when adding colour controls;
  honour a nonempty `NO_COLOR`. Detect terminal capability and handle `TERM=dumb`.
  Disabling colour should not suppress useful results or progress. A banner
  explicitly requested on its own may emit plain artwork to stdout.
- Derive progress from real bytes, records, files, or completed work. Name the
  phase and unit; use no percentage where the total is unknown. Throttle redraws
  and handle small terminals. Do not add artificial delays to production code.
  Neutralize terminal controls in untrusted filenames and messages.
- Python/MCP/JSON results contain data, never banners or escape sequences.
  Route adapters through the same supported application logic when applicable;
  importing a module must not start a GUI, scan, conversion, or network action.

## GUI profile

- Present the identity/version in an appropriate title or About view. Use native
  progress, cancellation, readable status, and accessible controls. Terminal
  flags are unnecessary unless the application exposes a CLI too.
- Preserve source data and explicit review workflows. For Playlist Doctor,
  recommendations remain candidates until approved; save repaired copies.
  A design or packaging update must not silently change that behaviour.

## Data and outputs

- Default to reading sources and writing separate outputs. Preserve byte-level
  contracts; make lossy conversion explicit. Respect project-specific resume
  and atomic-write semantics. New multi-file result runs should have unique,
  readable timestamp directories; use collision suffixes instead of overwriting.
- Use documented file/schema handoffs between independent tools. Validate the
  selected paths and checksums when a manifest supplies them; a checksum is
  integrity evidence, not a signature or proof of authenticity. Share logic
  intentionally, with parity checks for maintained snapshots.
- Password-tool profile: do not guess boundaries from the first colon, conflate
  usernames with passwords, or destroy control/non-UTF-8 bytes. Preserve exact
  hex exports and distinguish deduplicated-entry, password, and account counts.
- Converter profile: identify input schemas and keep fixture/source review,
  real-report conversion, and live import validation distinct. Preparing an
  AttackForge document does not authorize uploading it to a tenant.
- Scanner profile: scope and resume evidence are part of the contract. Use
  mocks/dry runs for demonstrations unless a live run is explicitly authorized.
  An absence of observations is not proof of isolation or compliance.
- For standalone offline dashboards, embed needed CSS/JS/logos and verify no
  network requests. Preserve accurately documented external dependencies in
  existing reports until that work is requested; do not label CDN reports offline.

## Demonstrations

- Supply small synthetic or explicitly approved public fixtures, separately
  from private assessment/test data. Record real application output, with a
  command that readers can repeat. Include a terminal GIF for README viewing
  and a portable asciicast when useful; use screenshots for GUI workflows.
- Keep a rebuild script and explain any development-only rendering dependency.
  Replay pacing and neutral path substitutions are acceptable if disclosed;
  do not fabricate counters, elapsed times, scans, successful imports, or features.
- Rebuild media after version/CLI changes. Review a readable completed frame and
  the important transitions. Verify labels, options, sample counts, and source
  preservation; do not publish customer paths, identifiers, or secrets in frames.

## Validation and release

- Run the repository's established checks and focused tests for meaningful new
  behaviour. Verify help/version, pipes/redirects, opt-outs, and public API
  behaviour when changing the CLI. Validate GUI flows when they change. Match
  claims to what actually ran; state simulated or unverified integrations.
- Build from an explicit source/package manifest. Include required assets and
  skills; exclude environments, private fixtures, outputs, legacy files, and
  expanded wordlists. Gitignore alone is not a release boundary. Scan text and
  visually inspect media before upload; a regex cannot prove absence of secrets.
- Test the built/extracted package or installed entry points as appropriate.
  Verify versions across runtime metadata, README, changelog, demos, tag, and
  assets. Produce a checksum manifest for downloadable archives.
- Publish only within the user's requested repository, audience, and visibility.
  Preserve unrelated remote changes, verify the target head before updating it,
  and never push an unreviewed local history or data directory. If a connector
  lacks a release capability, use an available authenticated supported path;
  do not claim a source commit is a published GitHub Release.
- After publication, verify the tag points at the intended code, the release is
  not an unintended draft/prerelease, the file set is correct, and uploaded asset
  digests match locally built artifacts. Keep local source and installed skills
  synchronized when those copies were part of the authorized task.
