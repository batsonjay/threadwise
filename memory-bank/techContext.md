# Technology context

Version: 2
Updated: 2026-11-27

This file owns tooling, setup, configuration, and verification constraints.

The current repository contains Markdown guidance, Cline workflows, Claude Code routing/skills, and license files. There is no package manifest, application runtime, installer, or automated test framework. Do not invent build or test commands, install dependencies to validate documentation, or copy the development scaffold into another project.

The first product increment uses plain-file templates and manual adoption runbooks. No programming language, package manager, CLI, database, or hosted infrastructure has been selected. Select any later verification tooling explicitly when the relevant implementation phase requires it.

Cline and Claude Code are the initial adapter targets. Record relevant tool versions and configuration when verifying their behavior; thin routing files alone do not establish compatibility. Keep synthetic checks isolated from real project data and global agent settings.

The project is GPL-3.0-only with the additional permission in [LICENSE-EXCEPTION](../LICENSE-EXCEPTION). No downstream files are designated yet; designate actual product templates before inviting manual or automated adoption. If a package manifest is later added, its license field must be `GPL-3.0-only` and accompanying documentation must point to the exception without inventing an SPDX identifier for it.
