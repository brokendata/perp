# Project build guidance

The reusable [Brokendata Project Build skill](../skills/brokendata-project-build/SKILL.md)
contains the [shared conventions](../skills/brokendata-project-build/references/project-guidelines.md)
for branding, CLI/GUI presentation, documentation, synthetic demos, and releases.
They also cover compact README info bars, friendly user-facing copy, and
`pyproject.toml` defaults for Python tools.
It includes profiles for perp, potofgold, tool2attackforge, cdescan, and the local
Playlist Doctor project, plus a starting outline for future tools.

The repository copy is the maintainable source. An installed copy is independent;
update the complete skill folder after reviewing changes. The skill applies
relevant conventions without imposing one interface or Python version on every
project, and does not grant permission to publish or run assessments.

`python3 scripts/prepare_release.py` also builds
`dist/brokendata-project-build-skill.zip` from the reviewed skill files.
