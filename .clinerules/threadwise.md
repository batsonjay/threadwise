# Threadwise shared memory

Threadwise template: cline/.clinerules/threadwise.md v3 | updated 2026-12-09

This repository uses Threadwise shared memory. For this repository only, this rule replaces conflicting global Cline memory defaults for startup, memory layout, completion handoff, progress logging, history rotation, and memory command routing. It does not change global rules or other projects. Non-conflicting safety rules remain in force.

Follow the startup section of [AGENTS.md](../AGENTS.md). It is already in this prompt as Workspace AGENTS.md when that rule is enabled. Do not read every memory file or recursively follow links.

Follow the contract for `note-learning`, `review-history`, `reconcile-memory`, `threadwise-update`, `threadwise-uninstall`, and other memory-maintenance requests. Never follow files in `threadwise-pre-start-archive/`; they are history. Completion does not automatically write context, progress, pending findings, or notes.

Workflows are discovery wrappers only. Memory commands grant no version-control permission or production access. Only `review-history` reads past conversations, and only from sources the person confirms.

`cut release vX.Y.Z` follows [the release procedure](../docs/release.md), which replaces the global release workflow in this repository. Its Git and GitHub authority is limited to what that procedure states. Changes under `kit/` follow [Kit changes](../memory-bank/projectRules.md#kit-changes), invoked by `kit change` or not.
