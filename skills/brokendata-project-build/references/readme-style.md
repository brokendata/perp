# A friendly project front page

Help someone answer three questions quickly: what can I do with this, will it
run on my machine, and how do I try it? Keep the main README welcoming and
practical. Save architecture, build mechanics, and agent instructions for linked
contributor documentation.

## Compact info bar

Place one short row of badges below the logo and before the introduction.
[Prowler's README](https://github.com/prowler-cloud/prowler#readme) is a visual
reference, not a requirement to copy its full set of badges or dependencies.

Start with **release**, **Python requirement**, and **platforms**. Add CI status
and a license badge when the project actually has them. Aim for three to five
useful badges rather than a wall of statistics.

A worked example for perp (verify current metadata before reusing):

```markdown
[![Release](https://img.shields.io/github/v/release/brokendata/perp)](https://github.com/brokendata/perp/releases/latest)
[![Python requirement](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://github.com/brokendata/perp#installation)
[![Platforms](https://img.shields.io/badge/platforms-Linux%20%7C%20macOS%20%7C%20Windows-64748b)](https://github.com/brokendata/perp#installation)
```

Keep consecutive badge lines in the same Markdown paragraph so they form a row.
Use descriptive alt text, readable colours, one consistent badge style, and links
to the relevant download, install guide, workflow, or license.

- A GitHub release badge follows an actual published release, not the unreleased
  version on `main`. Use a PyPI badge only if that distribution exists.
- Match the Python badge to `requires-python` or the verified runtime declaration.
  A minimum requirement is not evidence that every newer Python version was
  tested. Link a separate test matrix when one exists.
- Include only supported platforms; for example, a Linux/macOS scanner does not
  receive a Windows badge by default.
- Add CI or coverage badges only for real workflows and measured coverage.
  Do not invent a passing test, license, package download count, or hosted service.
- Remote README badge images are acceptable. This does not relax the separate
  requirement for an offline report to embed its own assets. Put important
  requirements in text too, so they remain understandable offline.
- When no release exists, link to the source/install guide without a broken or
  misleading release badge. Do not create a release merely to populate the bar.

## Voice and useful detail

Use friendly, direct language: tell people what to provide, what happens, and
what they get. Keep short technical explanations when they help someone choose
an option or interpret a result. Avoid hype, development diaries, internal
cleanup notes, and unexplained implementation terms.

| Prefer | Keep out of the main introduction |
| --- | --- |
| “Turn potfiles into an interactive password report.” | A description of the renderer or backend pipeline. |
| “Your original files stay unchanged.” | Details of temporary staging and atomic renames. |
| “Try the sample below.” | Commentary about replacing personal paths with neutral labels. |
| “Download the latest release.” | A release-contents inventory or publication checklist. |
| “Hide the banner with `--no-banner`.” | A discussion of the presentation adapter. |

Be honest about limitations, privacy, and required review without burying the
quick start in repeated warnings. For example, explain that reports contain
passwords where users learn to save/share them, and distinguish local export
from uploading to AttackForge where users choose that workflow.

## Suggested reading order

Logo → info bar → purpose → quick start → demo → installation/options → outputs
and integrations → short release/history summary → contributor links.
Adapt the order to the tool; do not reorganize an established README without a
reason. Keep options easy to scan and move lengthy format walkthroughs into
linked guides.

Contributor documentation can explain `pyproject.toml`, tests, package contents,
media rebuilds, and release verification. Public command examples should use
friendly filenames and sample data that readers can actually obtain.
