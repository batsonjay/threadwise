# Technology context

Version: 4
Updated: 2026-12-08

This file owns tooling, setup, configuration, and verification constraints.

The current repository contains Markdown guidance, Cline workflows, Claude Code routing/skills, and license files. There is no package manifest, application runtime, installer, or automated test framework. Do not invent build or test commands, install dependencies to validate documentation, or copy the development scaffold into another project.

The first product increment uses plain-file templates and agent runbooks, distributed as a release zip built with `git archive` (Git 2.38 or later for `--add-virtual-file`) and published with `gh`; see [the release procedure](../docs/release.md). No programming language, package manager, CLI, database, or hosted infrastructure has been selected for the product. Maintainer checks are Python 3 standard library only: `python3 evaluation/check-kit.py` (add `--zip FILE --version vX.Y.Z` for a built kit). Select any other verification tooling explicitly when the relevant implementation phase requires it.

Cline and Claude Code are the initial adapter targets. Record relevant tool versions and configuration when verifying their behavior; thin routing files alone do not establish compatibility. Keep synthetic checks isolated from real project data and global agent settings.

The project is GPL-3.0-only with the additional permission in [LICENSE-EXCEPTION](../LICENSE-EXCEPTION). The downstream files are the `kit/templates/` files listed in the exception; add any new template there before documentation directs copying it. If a package manifest is later added, its license field must be `GPL-3.0-only` and accompanying documentation must point to the exception without inventing an SPDX identifier for it.
