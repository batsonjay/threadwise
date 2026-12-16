# Threadwise install record

Threadwise record: install record, format 1

Update and uninstall rely on this file. Agents do not read it at startup. It is data, not a copy of a template: updates append to it and never replace it, and its format changes only through `migrate` entries in the kit's change log. Keep it accurate; append, do not rewrite. It stays valid if `threadwise-pre-start-archive/` is deleted: archived originals can then be restored from Git history, starting at the base commit below.

Kit version: unreleased
Installed: 2026-12-09 | branch main | base none - not adopted through the kit; aligned by hand on 2026-12-09, and Threadwise's own memory has existed since the initial commit (2367c35), so no pre-adoption state exists to restore
Source branch: none - no adoption branch was used; the alignment was made on main
Worktrees: none
Agents: Claude Code, Cline, Grok Build (formerly Cursor), added 2026-12-10 on branch grok-build-support

This is Threadwise's own development repository. Its installed copies track `kit/templates/` at the current commit and change only through the Kit changes process in `memory-bank/projectRules.md`, so between releases they are ahead of every release. Uninstall does not apply: there is no pre-adoption setup to restore.

## Archived

| Original path | Archive path | Live file |
|---|---|---|

## Created

AGENTS.md
CLAUDE.md
memory-bank/README.md
memory-bank/capture.md
memory-bank/history-review.md
memory-bank/reconciliation.md
memory-bank/pending/README.md
memory-bank/local/.gitignore
memory-bank/threadwise/install.md
memory-bank/threadwise/update.md
memory-bank/threadwise/uninstall.md
memory-bank/INDEX.md
memory-bank/activeContext.md
memory-bank/projectRules.md
memory-bank/projectbrief.md
memory-bank/productContext.md
memory-bank/systemPatterns.md
memory-bank/techContext.md
memory-bank/notes/.gitkeep
.claude/skills/note-learning/SKILL.md
.claude/skills/review-history/SKILL.md
.claude/skills/reconcile-memory/SKILL.md
.claude/skills/threadwise-update/SKILL.md
.claude/skills/threadwise-uninstall/SKILL.md
.clinerules/threadwise.md
.clinerules/workflows/note-learning.md
.clinerules/workflows/review-history.md
.clinerules/workflows/reconcile-memory.md
.clinerules/workflows/threadwise-update.md
.clinerules/workflows/threadwise-uninstall.md
.cursor/rules/threadwise.mdc
.cursor/skills/note-learning/SKILL.md
.cursor/skills/review-history/SKILL.md
.cursor/skills/reconcile-memory/SKILL.md
.cursor/skills/threadwise-update/SKILL.md
.cursor/skills/threadwise-uninstall/SKILL.md

## Edited live files

None. `AGENTS.md` and `CLAUDE.md` were written for this repository; their Threadwise blocks match the kit templates.

## Updates

| Date | From | To | Replaced, created, or removed; suggestions applied or declined |
|---|---|---|---|
| 2026-12-10 | unreleased | v0.2.0 | release commit |
| 2026-12-16 | v0.2.0 | v1.0.0 | release commit |
