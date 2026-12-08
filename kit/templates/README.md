# Threadwise templates

Version: 2
Updated: 2026-12-08

These files are installed into a downstream repository only by following [adopt.md](../runbooks/adopt.md) or [update.md](../runbooks/update.md). Do not copy this directory wholesale, and do not copy Threadwise's own root `AGENTS.md` or `memory-bank/`; those support Threadwise's development.

Names are inert so no agent loads a template as an instruction. Paths are relative to each group's directory. A template lands at the same path from the downstream repository root (archive templates land in `threadwise-pre-start-archive/`) after removing `.tmpl` and turning a leading `dot-` in any path segment into `.`. For example, `dot-claude/skills/note-learning/SKILL.md.tmpl` installs as `.claude/skills/note-learning/SKILL.md`, and `local/dot-gitignore.tmpl` as `local/.gitignore`.

| Group | Installed files | Ownership after adoption |
|---|---|---|
| `core/` | `AGENTS.md` block, `memory-bank/README.md`, `capture.md`, `history-review.md`, `reconciliation.md`, `pending/README.md`, `local/.gitignore` | Threadwise protocol. Keep edits minimal so upstream updates can be compared. The `AGENTS.md` block sits between `threadwise:start` and `threadwise:end` markers; the rest of that file belongs to the project. |
| `project/` | `memory-bank/INDEX.md`, `activeContext.md`, `projectRules.md`, `notes/.gitkeep`, and optional `projectbrief.md`, `productContext.md`, `systemPatterns.md`, `techContext.md` | Starters only. Project-owned from the moment they are filled in. Upstream changes never overwrite them. |
| `adapters/claude-code/` | `CLAUDE.md` import block, `.claude/skills/note-learning/`, `review-history/`, and `reconcile-memory/` (each `SKILL.md`) | Thin routes. Install only for agents the project uses. |
| `adapters/cline/` | `.clinerules/threadwise.md`, `.clinerules/workflows/note-learning.md`, `review-history.md`, `reconcile-memory.md` | Thin routes. Install only for agents the project uses. |
| `archive/` | `threadwise-pre-start-archive/README.md`, `install-manifest.md`, `threadwise-uninstall-README.md` | `README.md` and the manifest are filled at adoption and appended by updates. The uninstall README is protocol, replaced only by an update. |

Placeholders look like `{{...}}`. None should remain in an adopted repository.

Each protocol and adapter file carries a `Threadwise template` line or marker naming its template, version, and upstream update date, so an adopter can see which upstream revision a copy came from. This is the only version counter on those files; they have no separate `Version` field.

The designated installable files and their license terms are listed in `LICENSE-EXCEPTION`, at the kit root in a distributed kit and at the repository root in Threadwise's source.
