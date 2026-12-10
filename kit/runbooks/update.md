# Runbook: update Threadwise

Version: 5
Updated: 2026-12-10

For the coding agent. The person invoked `threadwise-update`, which downloaded this kit and sent you here, or unzipped this kit at the repository root and said `Update Threadwise using threadwise-kit/runbooks/update.md`. Inventory, send one notice, wait for "ok", then apply and verify. Follow the rules and name mapping in [adopt.md](adopt.md); its "Read nothing outside the repository" yields to the network reads in the bounds below. Nothing regenerates project-owned content. The goal is an installation equivalent to adopting this kit today, with every local edit and project-owned file preserved. Use judgment where the steps below do not anticipate a repository's state, and say what you inferred.

## Bounds

The bounds in `memory-bank/threadwise/update.md`, when installed, govern this runbook; this runbook narrows them and never widens them. Without that file the same bounds apply:

- **Network:** read only the `batsonjay/threadwise` GitHub repository's release metadata, release assets, and files at release tags, and only when a step below needs them and the person has invoked an update.
- **Writes:** only to Threadwise protocol files under `memory-bank/` (`README.md`, `capture.md`, `history-review.md`, `reconciliation.md`, `pending/README.md`, `local/.gitignore`, `threadwise/`); the marked blocks in `AGENTS.md` and `CLAUDE.md`; Threadwise adapter files under `.claude/skills/`, `.clinerules/`, `.cursor/rules/`, and `.cursor/skills/` that a kit template names; the README of an existing `threadwise-pre-start-archive/`, and deleting that folder only with the person's approval; and `threadwise-kit/` with any downloaded zip. Project-owned files change only through an individually approved suggestion. Any other path is asked about individually, outside the general "ok".
- **No** commands or scripts from the kit are run, and no version-control mutations.

## Change log

[CHANGES.md](../CHANGES.md) has one section per release, newest first. Each entry is tagged:

- `replace`: a protocol or adapter template changed or is new. Step 3 handles it; the entry explains why.
- `suggest`: an edit to a project-owned file (index, rules, context, references), for the person to approve or decline.
- `migrate`: a check-then-apply step, written against the end state. Skip it when its check finds nothing to do. Changes to records (the install record and the filled archive README) arrive only as `migrate`.
- `stop`: this release cannot be leapt over; the entry gives the reason. Step 2 refuses to leap past it.

## Procedure

1. **Installed version.** Read `memory-bank/threadwise/install.md`: the To column of the newest Updates row, otherwise its Kit version. An older kit kept the record at `threadwise-pre-start-archive/install-manifest.md`; read that instead. If neither exists but `AGENTS.md` has a `threadwise:start` marker, the record was lost: reconstruct it from the installed files' markers, the `threadwise:start` blocks, the adapters present, and Git history (the commit that first added `memory-bank/README.md` is the adoption; its parent is the base). Write it as `memory-bank/threadwise/install.md` in step 7, mark it `Reconstructed YYYY-MM-DD from installed files and Git history` below the format line, and list it in the notice. Its installed version is the newest release whose markers all match the installed files, otherwise `unknown`. If there is no marker either, Threadwise is not installed: stop and point to [adopt.md](adopt.md).
   - **`unreleased`:** the installation came from an unreleased build that may be older or newer than any release. Say so and ask before proceeding. If the person proceeds, treat it as `unknown`.
   - **A version with no CHANGES.md section:** treat it as `unknown`, and say so.
2. **Releases in range.** Target: `threadwise-kit/VERSION`. Select every CHANGES.md section after the installed version up to and including the target, oldest first; for `unknown`, select all. If a selected section other than the target's has a `stop` entry, refuse: tell the person "Update to <that version> first, commit, then run the update again", give the entry's reason, and make no changes.
3. **Compare protocol and adapter files.** For each template with a `Threadwise template` marker, find its installed counterpart (see [templates/README.md](../templates/README.md) for paths). The install record and the archive README are records, never replaced in this step; they change only through `migrate` entries.
   - **Comparison base, per file:** read the installed file's marker, find the newest release tag whose template carries that marker, and fetch `kit/templates/<path>` at that tag. If that fails, use the local commit that introduced the current marker into the installed file (`git log -S '<marker text>' -- <installed path>`), whose content is the upstream copy as first installed. Only if both fail, show the person the diff against the new template and let them judge which differences are local.
   - Plan to install the new template and carry each local edit forward, or to keep the local file, per the person's choice. For `AGENTS.md` and `CLAUDE.md`, only the text between the Threadwise markers changes.
   - **No installed counterpart:** a new adapter for an agent in use, or a new core protocol file, is a creation. Agents not in use get no adapters. Adding adapters for an agent the installation does not yet use, such as Grok Build, is an adopt.md repeat run ("Add an adapter"); mention that option in the notice when the kit supports an agent the install record does not list. An installed file that was deliberately removed (the install record says so, or the person confirms) stays absent; ask when unsure.
4. **Migrations and suggestions.** Collect the selected `migrate` entries, oldest first, and run each check read-only now. Collect the selected `suggest` entries whose target file still needs them; adapt the wording to how the project has edited that file, and show the exact edit.
5. **Uncommitted changes.** Stop and ask the person to commit or stash only when uncommitted changes touch files this update will change. List other uncommitted changes in the notice as pre-existing and untouched.
6. **Notice.** One notice: installed and target versions; each replacement and creation, each preserved local edit, each migration that applies, and each suggestion (approve or decline individually). Show any change to `memory-bank/threadwise/update.md` as its own diff, approved separately from the general "ok". Never touch `INDEX.md`, `activeContext.md`, `projectRules.md`, reference files, notes, pending findings, or archived originals except through an approved suggestion. Say kit deletion will be offered after verification. Close with "Nothing is staged or committed. ok?"
7. **Apply** in this order: migrations, oldest first; replacements and creations; approved suggestions. Record intentional local edits that are project policy in `projectRules.md` only with approval.
8. **Record.** Append a row to the install record's Updates table: date, from, to, files replaced, created, or removed, and suggestions applied or declined. Keep its Created list current: add every file this update created, and remove or rename entries for files a migration removed or moved, so uninstall stays complete. This step owns the Created list; migrations do not edit it.
9. **Verify** with [adopt Step 6](adopt.md#step-6-verify-and-finish) items 1, 3, 4, and 5. Then ask whether to delete `threadwise-kit/` and any downloaded kit zip, and delete only with confirmation. Remind the person to start a fresh agent session, review the diff, and commit.
