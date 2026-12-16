# Threadwise kit changes

Read by the [update runbook](runbooks/update.md). One section per release, newest first; a release without kit changes has an empty section. Each entry has one tag: `replace` (a protocol or adapter template changed or is new), `suggest` (an edit to a project-owned file, for the person to approve), `migrate` (a check-then-apply step written against the end state), or `stop` (this release cannot be leapt over). Paths are installed paths from the repository root, in backticks. Records (`memory-bank/threadwise/install.md` and `threadwise-pre-start-archive/README.md`) change only through `migrate`.

## v1.0.0 | 2026-12-16

- replace: `.clinerules/threadwise.md` v4 - link to the shared command routing table instead of listing the commands; retain the repository-specific override of conflicting Cline memory defaults.
- suggest: in `memory-bank/INDEX.md`, use the latest template's link to the shared command routing table in On-demand procedures in place of any of the five stock command entries. Preserve project-specific routes and caveats. This supersedes v0.2.0's suggestion to add the `threadwise-update` and `threadwise-uninstall` entries, but not its separate change to the closing "Not startup material" line.
- replace: `.cursor/rules/threadwise.mdc` v2, `.cursor/skills/note-learning/SKILL.md` v1, `.cursor/skills/review-history/SKILL.md` v1, `.cursor/skills/reconcile-memory/SKILL.md` v1, `.cursor/skills/threadwise-update/SKILL.md` v1, `.cursor/skills/threadwise-uninstall/SKILL.md` v1 (new, Grok Build, formerly Cursor) - `AGENTS.md` loads natively; the always-applied rule is a concise project-authority declaration and canonical pointers, below Team Rules and above conflicting memory instructions in User Rules for this repository only. Skills are pointers to shared procedures, with no independent authority or extra permissions. Created by an update only where Grok Build is in use; otherwise add them through adopt.md's "Add an adapter" repeat run.
- replace: `.claude/skills/note-learning/SKILL.md` v2, `.claude/skills/review-history/SKILL.md` v3, `.claude/skills/reconcile-memory/SKILL.md` v3, `.claude/skills/threadwise-update/SKILL.md` v2, `.claude/skills/threadwise-uninstall/SKILL.md` v2 - pointer only: permission language lives once, in the contract; every command runs only when typed (`disable-model-invocation: true`), since Grok Build also loads `.claude/skills/`.
- replace: `.clinerules/workflows/note-learning.md` v2, `.clinerules/workflows/review-history.md` v3, `.clinerules/workflows/reconcile-memory.md` v2, `.clinerules/workflows/threadwise-update.md` v2, `.clinerules/workflows/threadwise-uninstall.md` v2 - pointer only, as above.
- replace: `memory-bank/capture.md` v3, `memory-bank/reconciliation.md` v3 - name the Grok Build route.
- replace: `memory-bank/history-review.md` v5 - names the Grok Build route and its candidate history stores, with read-only handling of `state.vscdb`.
- replace: `memory-bank/threadwise/update.md` v3 - its write bounds include Threadwise adapter files under `.cursor/rules/` and `.cursor/skills/`, and it adds a separately consented, optional GitHub star flow after a verified upgrade, using an existing authenticated CLI or MCP connection only, with already-starred checks and a manual-link fallback. Shown as its own diff and approved separately; new permissions take effect on the next update, not the one installing them. The update runbook offers only the manual link when the optional-star procedure was not installed at invocation. No invitation after initial adoption, failed or no-op updates, or unknown starting versions; no account or preference data is recorded.
- replace: `memory-bank/threadwise/uninstall.md` v2 - removes Threadwise adapters under `.cursor/` and restores `.mdc.archived` originals.

## v0.2.0 | 2026-12-10

- migrate: if `threadwise-pre-start-archive/install-manifest.md` exists and `memory-bank/threadwise/install.md` does not, create `memory-bank/threadwise/install.md` from its template (format 1), carrying every field, mapping, created path, and edited-file record over unchanged. The record now lives outside the archive, so the archive can be deleted after adoption. Expand the base commit to a full SHA when Git can resolve it. Move existing update rows to the new Updates table with From and To columns. Then delete the old manifest.
- migrate: if `threadwise-pre-start-archive/threadwise-uninstall-README.md` exists, delete it; `memory-bank/threadwise/uninstall.md` replaces it.
- migrate: if `threadwise-pre-start-archive/README.md` exists, says `not needed - nothing archived`, and there is no `originals/`, offer to delete the whole `threadwise-pre-start-archive/`; nothing in it is needed any longer. Otherwise, if `threadwise-pre-start-archive/README.md` exists, replace it with the new template, keeping the adoption date and the `Archive review` line as they are. If it does not exist, do nothing; an update never creates the archive.
- replace: `memory-bank/threadwise/update.md` v1 (new) - the `threadwise-update` procedure: downloads a release kit from GitHub and follows its update runbook, within bounds fixed in this file.
- replace: `memory-bank/threadwise/uninstall.md` v1 (new) - the uninstall procedure, moved out of the archive and able to restore originals from the base commit when the archive is gone.
- replace: `.claude/skills/threadwise-update/SKILL.md` v1, `.claude/skills/threadwise-uninstall/SKILL.md` v1 (new, Claude Code) and `.clinerules/workflows/threadwise-update.md` v1, `.clinerules/workflows/threadwise-uninstall.md` v1 (new, Cline).
- replace: `memory-bank/README.md` v5 - startup reads named once, in the AGENTS.md block; `threadwise/` ownership, the update release source, the two new commands, and reading the archive's README and file list during an update; `local/` keeps history review state between runs.
- replace: `.clinerules/threadwise.md` v3 - startup defers to `AGENTS.md`; routes the two new commands.
- replace: `memory-bank/history-review.md` v4 - skips the archive review when the archive was deleted; names its state files (a coverage record and a per-session inventory) and keeps them after a run; resumes an interrupted run and records a tip, after which an optional catch-up run starts; keeps state in the main checkout when run from a linked worktree.
- replace: `.claude/skills/review-history/SKILL.md` v2, `.clinerules/workflows/review-history.md` v2 - restrict writes to shared memory, allowing history review's ignored local state.
- suggest: in `memory-bank/INDEX.md`, replace the opening sentence that lists the startup reads with the new template's first paragraph, which defers to `AGENTS.md`.
- suggest: in `memory-bank/INDEX.md`, add the template's `threadwise-update` and `threadwise-uninstall` lines to On-demand procedures, and replace the closing "Not startup material" line with the template's, which adds `memory-bank/threadwise/` and allows for a deleted archive.

## v0.1.1 | 2026-12-08

- replace: `memory-bank/history-review.md` v2 - source discovery for Cline's session and legacy stores, and freshness checks.
- replace: `threadwise-pre-start-archive/threadwise-uninstall-README.md` v2 - blocks only on uncommitted changes to paths uninstall touches.
- replace: `threadwise-pre-start-archive/README.md` v2 - describes the `not needed - nothing archived` state.
- migrate: if `threadwise-pre-start-archive/install-manifest.md` exists and lacks `Source branch:` and `Worktrees:` lines, add them after `Installed:`, filled from Git where clear, otherwise `none` with the reason. If the manifest does not exist, do nothing.

## v0.1.0 | 2026-12-08

- replace: first kit release; every template is new.
