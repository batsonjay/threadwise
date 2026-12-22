# Technology context

Version: 7
Updated: 2026-12-22

This file owns tooling, setup, configuration, and verification constraints.

The current repository contains Markdown guidance, agent adapters, and license files. There is no package manifest, application runtime, installer, or automated test framework. Do not invent build or test commands, install dependencies to validate documentation, or copy the development scaffold into another project.

The first product increment uses plain-file templates and agent runbooks, distributed as a release zip built with `git archive` (Git 2.38 or later for `--add-virtual-file`) and published with `gh`; see [the release procedure](../docs/release.md). No programming language, package manager, CLI, database, or hosted infrastructure has been selected for the product. Maintainer checks are Python 3 standard library only: `python3 evaluation/check-kit.py` (add `--zip FILE --version vX.Y.Z` for a built kit). Select any other verification tooling explicitly when the relevant implementation phase requires it.

Cline, Claude Code, and Grok Build (formerly Cursor) share the command skills under `.claude/skills/`; the [template map](../kit/templates/README.md) lists installed paths. `check-kit.py` requires one intent-gated pointer to the canonical procedure per shipped command and checks the frontmatter. Cline v4.1.30 can load a matching skill automatically despite the flag, so the pointer and procedure distinguish loading from permission to start.

Record relevant tool versions and configuration when verifying behavior; static checks alone do not establish compatibility. Agent-specific observations and gaps belong in evaluation records, such as the [Grok Build verification record](../evaluation/grok-build-verification.md). Keep synthetic checks isolated from real project data; any temporary global rule change requires the person's explicit approval and cleanup.

The project is GPL-3.0-only with the additional permission in [LICENSE-EXCEPTION](../LICENSE-EXCEPTION). The downstream files are the `kit/templates/` files listed in the exception; add any new template there before documentation directs copying it. If a package manifest is later added, its license field must be `GPL-3.0-only` and accompanying documentation must point to the exception without inventing an SPDX identifier for it.
