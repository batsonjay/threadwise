# Runbook: update Threadwise

Version: 1
Updated: 2026-12-08

For the coding agent. The person unzipped a newer kit at the repository root and invoked this with `Update Threadwise using threadwise-kit/runbooks/update.md`. Updates are manual and reviewed; nothing regenerates project-owned content. Follow the rules and name mapping in [adopt.md](adopt.md).

1. **Preconditions.** `threadwise-pre-start-archive/install-manifest.md` exists; otherwise this repository is not adopted, so stop. Record the installed kit version from the manifest and the new one from `threadwise-kit/VERSION`. A `threadwise-kit-*.zip` at the root is part of the kit; delete it with `threadwise-kit/`. Stop and ask the person to commit or stash only when uncommitted changes touch files the update may replace (the files listed as created in the manifest, and the marked blocks in `AGENTS.md` and `CLAUDE.md`). List other uncommitted changes in the notice as pre-existing and untouched.
2. **Compare protocol and adapter files.** For each installed file with a `Threadwise template` line or marker, compare its version with the matching template. For each newer template, diff the installed copy against both the new template and its own installed version, so local edits are visible.
3. **Find additions.** A template in the new kit with no installed counterpart (for example a new adapter for an agent in use) is a candidate creation. A template removed upstream is listed for the person to decide; never delete it silently.
4. **Notice.** List each replacement, creation, and preserved local edit. For `AGENTS.md` and `CLAUDE.md`, only the content between the Threadwise markers changes. Replace `threadwise-pre-start-archive/threadwise-uninstall-README.md` if its template is newer. Never touch `INDEX.md`, `activeContext.md`, `projectRules.md`, reference files, notes, pending findings, archived originals, or the archive `README.md`. If an upstream change affects their structure, describe the manual edit for the person to approve separately. Ask for "ok".
5. **Apply.** Make the listed changes. Record intentional local edits that are project policy in `projectRules.md` only with approval. Append new created files and the new kit version to the manifest, so uninstall stays complete.
6. **Verify** with [adopt Step 6](adopt.md#step-6-verify-and-finish) items 1, 3, 4, and 5, then delete `threadwise-kit/` and any kit zip if the "ok" included them. Remind the person to start a fresh agent session, review the diff, and commit.
