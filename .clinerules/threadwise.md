# Threadwise memory overlay

Version: 1
Updated: 2026-11-27

This repository rule replaces conflicting global Cline defaults for startup, layout, completion handoff, progress logging, history rotation, and memory command routing. Do not change global rules or other projects. Non-conflicting safety rules remain in force.

Start with [AGENTS.md](../AGENTS.md), [the contract](../memory-bank/README.md), [the index](../memory-bank/INDEX.md), and [working context](../memory-bank/activeContext.md). Do not read every memory file or recursively follow links. Read [project rules](../memory-bank/projectRules.md) before implementation, tests, documentation edits, or state changes.

Follow the contract for `note-learning`, `reconcile-memory`, `update memory bank`, `dry memory update`, and rebalance commands. Do not use the global full-bank load, two-step completion handoff, automatic progress entry, or history rotation. Completion does not automatically write context, progress, pending findings, or notes. An explicit request to review every memory file still permits that scoped review.

Workflows are discovery wrappers only. Memory commands grant no Git permission, production access, or private-history mining.
