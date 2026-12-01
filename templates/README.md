# Threadwise templates

Version: 1
Updated: 2026-12-01

These files are copied into a downstream repository by following an [adoption runbook](../docs/adoption.md). Do not copy this directory wholesale, and do not copy Threadwise's own root `AGENTS.md` or `memory-bank/`; those support Threadwise's development.

Paths below are relative to each group's directory and map to the same path from the downstream repository root.

| Group | Files | Ownership after adoption |
|---|---|---|
| `core/` | `AGENTS.md` block, `memory-bank/README.md`, `capture.md`, `reconciliation.md`, `pending/README.md`, `local/.gitignore` | Threadwise protocol. Keep edits minimal so upstream updates can be compared. The `AGENTS.md` block sits between `threadwise:start` and `threadwise:end` markers; the rest of that file belongs to the project. |
| `project/` | `memory-bank/INDEX.md`, `activeContext.md`, `projectRules.md`, `notes/.gitkeep`, and optional `projectbrief.md`, `productContext.md`, `systemPatterns.md`, `techContext.md` | Starters only. Project-owned from the moment they are filled in. Upstream changes never overwrite them. |
| `adapters/claude-code/` | `CLAUDE.md` import block, `.claude/skills/note-learning/SKILL.md`, `.claude/skills/reconcile-memory/SKILL.md` | Thin routes. Install only for agents the project uses. |
| `adapters/cline/` | `.clinerules/threadwise.md`, `.clinerules/workflows/note-learning.md`, `.clinerules/workflows/reconcile-memory.md` | Thin routes. Install only for agents the project uses. |

Placeholders look like `{{...}}`. None should remain in an adopted repository.

Each protocol and adapter file carries a `Threadwise template` line or marker naming its template, version, and upstream update date, so an adopter can see which upstream revision a copy came from. This is the only version counter on those files; they have no separate `Version` field.

The designated installable files and their license terms are listed in [LICENSE-EXCEPTION](../LICENSE-EXCEPTION).
