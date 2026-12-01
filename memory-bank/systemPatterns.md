# System patterns

Version: 2
Updated: 2026-11-27

This file owns architecture, state ownership, and invariants.

## Current development system

The root `AGENTS.md`, `CLAUDE.md`, Cline overlay, and `memory-bank/` are Threadwise's own development environment. Their reading, writing, authority, and curation behavior is owned by [the contract](README.md), not by product examples or future templates.

## Approved product boundaries

These are selected design boundaries, not claims that the product artifacts already exist. The [implementation plan](../docs/Threadwise-project.md#staged-implementation-plan) owns delivery status.

- `templates/` owns portable shared protocol and neutral project-context templates, with thin selectable agent adapters. Procedures have one shared owner rather than agent-specific copies.
- `docs/` owns adoption and maintenance runbooks; `examples/` contains labeled walkthroughs; `evaluation/` holds maintainer-facing fixtures and checks. The public README routes adopters rather than duplicating the protocol.
- Existing project documents retain authority. Adoption uses reviewed additive edits, preserves customizations, and stops on unresolved collisions. Template files and downstream project-owned content have explicit ownership.
- Assessment, specific approval, pending storage, current-source review, curated guidance, and retirement remain distinct. Pending findings never become instructions merely because an agent can read them.
- Review is a separable operation, allowing future on-demand or scheduled asynchronous AI review under explicit project authority. No scheduler, runner, queue service, or delegated approval is implemented by this design decision.
- Change delivery remains outside memory ownership.
