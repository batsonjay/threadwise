# Threadwise shared memory

Threadwise template: cline/.clinerules/threadwise.md v1 | updated 2026-12-01

This repository uses Threadwise shared memory. For this repository only, this rule replaces conflicting global Cline memory defaults for startup, memory layout, completion handoff, progress logging, history rotation, and memory command routing. It does not change global rules or other projects. Non-conflicting safety rules remain in force.

Start with [AGENTS.md](../AGENTS.md), [the contract](../memory-bank/README.md), [the index](../memory-bank/INDEX.md), and [working context](../memory-bank/activeContext.md). Do not read every memory file or recursively follow links. Read [project rules](../memory-bank/projectRules.md) before implementation, tests, documentation edits, or state changes.

Follow the contract for `note-learning`, `reconcile-memory`, and other memory-maintenance requests. Completion does not automatically write context, progress, pending findings, or notes.

Workflows are discovery wrappers only. Memory commands grant no version-control permission, production access, or private-history mining.
