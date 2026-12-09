# Python project metadata and packaging

Use `pyproject.toml` as the default configuration for new Python tools, following
the [Python Packaging User Guide](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).
Retain an existing supported build backend rather than switching for style alone.

## What belongs there

- Build backend and its requirements under `[build-system]`.
- Distribution name, purpose, README, Python requirement, version declaration,
  actual runtime dependencies, and verified project URLs under `[project]`.
- CLI commands under `[project.scripts]`, or a GUI launcher under
  `[project.gui-scripts]` when appropriate. Entry points must call real functions.
- User-selectable features, such as Excel export, under
  `[project.optional-dependencies]`. Keep development-only dependencies separate,
  using the project's existing extras or dependency-group workflow.
- Configuration for tools actually used by the project under their `[tool.*]`
  sections. Do not add unused formatters, test runners, or plugins.

Keep one authoritative version source. A small version-only Python module with
build-backend metadata reading that literal is one option; generated metadata or
an established VCS-version workflow is another. Do not import the application to
discover a version if doing so starts work or requires optional dependencies.
`--version`, the banner, package metadata, release tag, and docs must agree.

Declare only the Python range and platforms the project supports. Do not copy a
minimum version from another tool. Do not invent author contact information,
package-index availability, or a license. If no license has been selected, leave
the license declaration out and preserve any existing upstream notices.

## Starting template

The [CLI template](../assets/pyproject-cli.toml) uses setuptools and a `src` layout
as an example. Adapt it to the actual project rather than renaming a mature
codebase to fit it. It expects:

```text
pyproject.toml
README.md
src/example_tool/__init__.py
src/example_tool/_version.py    # __version__ = "0.1.0"
src/example_tool/cli.py         # def main(): ...
```

The CLI should import its version from the same `_version.py` module. Replace
the example name, description, Python requirement, and entry point, then add only
needed dependencies and verified URLs. For a GUI, replace the script entry with
an appropriate `[project.gui-scripts]` launcher. See
[setuptools configuration](https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html)
when adapting discovery, version loading, or resource inclusion.

## Existing scripts and resources

Adding metadata alone does not make a tool safely installable. Inspect flat-module
names, imports, path-relative resources, templates, logos, schemas, and skill files
before adding entry points. Keep direct-script usage working when it is supported.
Do not claim `pipx install` works until the built installation has been exercised.
If the task is limited to tooling configuration, do not pretend that a tooling-only
`pyproject.toml` defines an installable distribution.

Keep the standard runtime lightweight. Build backends are build dependencies,
not a reason to require setuptools when running a dependency-free script.
Use apt for available Kali packages, pip in a virtual environment for imported
libraries, and pipx for an installable application. Package metadata is not an
environment lock file or permission to publish to PyPI.

## Before advertising installation

Build the source distribution and wheel using the selected backend. Check their
contents for missing resources or private files. Install the wheel in a clean
environment, run the installed command from outside the source checkout, and
exercise help/version plus a small synthetic workflow. Check the built version,
Python requirement, and optional dependencies against the README info bar.

Use the existing release allowlist for source archives, but also inspect wheel
and sdist inclusion: `.gitignore` and a separate ZIP allowlist do not determine
what a packaging backend includes. Keep tests for the actual installation and
resource behaviour, rather than tests that merely match metadata wording.
