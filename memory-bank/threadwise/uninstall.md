# Uninstall Threadwise

Threadwise template: memory-bank/threadwise/uninstall.md v3 | updated 2026-12-22

For a person: say `threadwise-uninstall` to your coding agent. No kit or network access is needed. Your agent setup returns to what it was before adoption, and everything learned under Threadwise is kept in `threadwise-uninstall-archive/`. Nothing is committed for you.

For the agent: follow these steps only when a person has invoked them. Work from the repository root, touch only this repository, read nothing outside it, and never stage, commit, push, or switch branches unless the person's "ok" includes a branch. Use plain file operations; read-only Git commands are allowed. [install.md](install.md) is the record of what to reverse. Execute step 1 moves `memory-bank/`, so this file and the record end up in `threadwise-uninstall-archive/<YYYY-MM-DD>/memory-bank/threadwise/`. Read both fully before executing, and use those paths afterwards. Archived names are inert: `dot-` stands for a leading `.` in a path segment, `AGENTS.archived.md`, `CLAUDE.archived.md`, `SKILL.archived.md` stand for `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, and a trailing `.mdc.archived` stands for `.mdc`.

## 1. Preconditions

1. Read the record. If it is missing or unreadable, stop and suggest `threadwise-update`, whose kit runbook rebuilds a lost record; then run this again.
2. Find a source for each original the record lists as archived, in this order: its copy in `threadwise-pre-start-archive/` if present; otherwise, because the archive was deleted, the file as committed at the record's base commit (`git show <base>:<original path>`; for a directory, each file under it at that commit); otherwise the archived copy as it last existed in Git history (`git log --diff-filter=D -n 1 -- threadwise-pre-start-archive/originals/<inert path>` finds the deleting commit; read the file from its parent). If none exists, list it as not restorable.
3. Stop and ask the person to commit or stash only when uncommitted changes touch paths uninstall will move, delete, or restore: `memory-bank/`, `threadwise-pre-start-archive/`, and the files the record lists. List other uncommitted changes in the notice as pre-existing and untouched. Suggest a branch if on the default branch.
4. List what cannot be restored automatically: originals without a source, originals whose path is now occupied by something not in the record, and edited live files that changed after installation outside the Threadwise block and the recorded removal. Ask about each before the notice. Options: restore and keep the current version beside it as `<name>.threadwise-era`, keep the current file, or defer.

## 2. Notice

List by exact path, then ask for "ok":

- **Keep Threadwise-era knowledge:** move the whole current `memory-bank/` (notes, pending findings, references, index, rules, working context, and `threadwise/`) to `threadwise-uninstall-archive/<YYYY-MM-DD>/memory-bank/`. Mention ignored `memory-bank/local/` scratch separately; it moves too unless the person says to delete it. Also move there any `.clinerules/carried-over.md` the record lists as created.
- **Remove Threadwise adapters:** delete the files the record lists as created under `.claude/skills/`, `.clinerules/`, and `.cursor/` (other than carried-over files, moved above). If one was edited after installation, move it to the uninstall archive with an inert name instead.
- **Edited live files:** for `AGENTS.md`, `CLAUDE.md`, and others the record lists, restore the original. For a "block only" entry, remove only the marked Threadwise block and leave the rest of the file in place. A file the record lists as created (not edited) has its Threadwise block removed; delete it only if it is empty or only its template title remains.
- **Moved files:** restore each original to its original path under its real name.
- **Restore sources:** for each original, the archive, the base commit, or the archive's Git history. Never restore retired Threadwise routes from `memory-bank/threadwise/retired-adapters/`; those backups move with `memory-bank/` and stay inert.
- **The archive itself:** if present, delete `threadwise-pre-start-archive/` after restored files are verified. Version control keeps its history. Say so, and keep it instead if the person prefers.
- **Not touched:** global agent settings and personal memory, unrelated configuration, and project documents.
- End with: "Nothing is staged or committed. ok?"

## 3. Execute

1. Create `threadwise-uninstall-archive/<YYYY-MM-DD>/` and move the Threadwise-era content into it first, so restored originals never overwrite it. Add a short `README.md` there saying what it holds, that it is history rather than guidance, and that its notes and references are plain Markdown worth moving into project documentation.
2. Remove the adapters as listed.
3. Restore originals, converting inert names back. Confirm each restored file is byte-identical to its source: `cmp` against the archived copy, or a comparison with the `git show` output.
4. Remove the pre-start archive if the "ok" included it.

## 4. Verify and report

1. `git status` and `git diff` show only the announced changes.
2. No `threadwise:start` marker remains in any live file. No live link points into `memory-bank/` Threadwise files that were moved.
3. Restored files are byte-identical to their sources.
4. Report what was restored, kept, and removed, and any open item. Tell the person to start a fresh agent session, review the diff, and commit through their normal practice.
