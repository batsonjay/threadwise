# System patterns

Version: 4
Updated: 2026-12-09

This file owns architecture, state ownership, and invariants.

## Current development system

The root `AGENTS.md`, `CLAUDE.md`, Cline overlay, and `memory-bank/` are Threadwise's own development environment. Their reading, writing, authority, and curation behavior is owned by [the contract](README.md), not by product examples or future templates.

## Approved product boundaries

These are selected design boundaries, not claims that the product artifacts already exist. The [implementation plan](../docs/Threadwise-project.md#staged-implementation-plan) owns delivery status.

- `kit/` is the shipped `threadwise-kit/` folder: agent runbooks and inert-named templates (`.tmpl`, `dot-` segments) for portable protocol, project-context starters, thin selectable agent adapters, and the pre-start archive. Inert names keep agents from auto-loading templates in Threadwise's own repository and in an adopter's workspace. Procedures have one shared owner rather than agent-specific copies.
- `docs/` holds human documentation; agent-facing procedure lives in `kit/runbooks/` and the installed protocol. `examples/` contains labeled walkthroughs; `evaluation/` holds maintainer-facing fixtures and checks. The public README routes adopters rather than duplicating the protocol.
- Existing project documents retain authority and stay in place. Adoption archives the prior agent memory setup unchanged under inert names in `threadwise-pre-start-archive/`, keeps unrelated agent configuration live, installs a clean `memory-bank/`, and stops on unresolved collisions. The install record and the update and uninstall procedures live in `memory-bank/threadwise/`, so the archive is optional after adoption: uninstall restores from it or from the recorded base commit, without a kit. Template files and downstream project-owned content have explicit ownership.
- Updates leap from the installed release to the target. Replaced files depend only on the end state. `kit/CHANGES.md` carries tagged `migrate` (check-then-apply) and `suggest` (project-owned edits) entries. `stop` marks the rare release that cannot be leapt over; the update refuses and asks the person to update to it first and commit. No release is a stop so far. Records (the install record and the filled archive README) are data, changed only through `migrate`. The installed `threadwise-update` procedure fixes the download source, a write allowlist, and other bounds; the downloaded kit's runbook supplies the steps and may only narrow those bounds.
- This repository is an installation like any other, with one difference: its installed copies track `kit/templates/` at the current commit and change only through Kit changes, so between releases they are ahead of every release.
- Conversation histories are read only by human-invoked `review-history` from person-confirmed sources. Capture covers the current thread; reconciliation curates pending findings without reading histories.
- Assessment, specific approval, pending storage, current-source review, curated guidance, and retirement remain distinct. Pending findings never become instructions merely because an agent can read them.
- Review is a separable operation, allowing future on-demand or scheduled asynchronous AI review under explicit project authority. No scheduler, runner, queue service, or delegated approval is implemented by this design decision.
- Change delivery remains outside memory ownership.
