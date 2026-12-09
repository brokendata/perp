---
name: brokendata-project-build
description: Build, update, or prepare releases of Brokendata tools with consistent branding, terminal or GUI behaviour, documentation, synthetic demos, and packaging. Use for new tools and cross-project consistency work; not for running assessments, converting customer data, or publishing without authorization.
metadata:
  version: "1.1.0"
---

# Brokendata project build

Apply the shared conventions to the requested project, preserving its language,
runtime, architecture, output contracts, and existing user choices. Consistency
does not require converting a GUI into a CLI or adding integrations everywhere.

Read [project-guidelines.md](references/project-guidelines.md) for implementation
and release conventions. Use [readme-style.md](references/readme-style.md) for
the compact info bar and friendly user-facing copy. For Python project metadata
or installation work, read [python-packaging.md](references/python-packaging.md).
For an existing tool, read its entry in
[projects.md](references/projects.md), then verify the current repository metadata,
README, project instructions, entry points, and relevant tests. The catalogue is
orientation, not an assertion of current version or permission to change siblings.

For a new tool, agree or infer its name, purpose, interface (CLI, GUI, library,
converter, scanner), target platforms, supported runtime, and outputs from the
request. Record the choices in the project's own guidance. Use
[new-project.md](references/new-project.md) as a compact starting point. Do not
invent a GitHub repository, license, supported platform, or successful validation.

Keep normal work scoped to the requested tool. Inspect companion interfaces when
needed and update shared contracts deliberately; do not perform a fleet-wide
refactor merely because this skill is active. Do not install an MCP server or
publish findings as a side effect of building a CLI or installing a skill.

Prepare implementation, concise docs, realistic synthetic demonstrations, and
appropriate checks. When publication is requested, package only reviewed files,
then verify the resulting remote commit, tag, release assets, and visibility.
Report the concrete change, validation, and any remaining limitation. Creation
or installation of this skill does not authorize future external actions.
