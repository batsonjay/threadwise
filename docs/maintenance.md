# Use and maintain Threadwise

Version: 2
Updated: 2026-12-01

This runbook assumes an [adopted](adoption.md) repository. It covers routine learning, curation, team ownership, upstream updates, and removal.

## Capture a lesson

After an expensive wrong turn, correction, or investigation, say `note-learning` (or use the Claude Code skill or Cline workflow). The agent assesses the work, presents qualifying candidates, and writes nothing until you approve specific findings. Approved findings go to `memory-bank/pending/` as separate files. Most sessions qualify for nothing, and the agent should say so once.

## Curate

When pending findings accumulate, or a note looks stale, say `reconcile-memory`. The agent checks each pending finding and note against current sources, then proposes notes, merges, revisions, retirements, or better homes (a documentation fix or an automated check). After you approve specific changes, it writes the notes, adds one trigger per note to `INDEX.md`, and removes only the processed pending entries. Keep within the note budget in `projectRules.md`.

Retirement is normal. Retire a note when its source changes, when canonical documentation now covers it, or when its trigger never fires.

## Working context

Update `activeContext.md` only when the focus changes and a person directs the update. Keep it short. It is not a task list or a history.

## Teams

- Memory files are ordinary repository files. Changes follow your existing branching and review practice. Threadwise adds no reviewer.
- `projectRules.md` states who may approve a finding. Approving a pending finding and merging a curated note can be different steps if your review practice makes them so.
- Separate pending files per finding keep concurrent capture from conflicting. Resolve conflicts in `INDEX.md` by keeping one trigger per note.
- A contributor's personal agent memory and global rules stay personal. Shared guidance goes in the repository through capture and curation.

## Update from upstream

Updates are manual and reviewed. Nothing regenerates project content.

1. Compare the `Threadwise template` line or marker version in each installed protocol and adapter file with the same file in the current Threadwise `templates/`.
2. For each newer template, diff the installed copy against the new template. Look at local edits in the installed copy as well as the upstream change.
3. Propose the exact replacement for each protocol or adapter file. Preserve intentional local edits, or record them in `projectRules.md` if they are project policy. For `AGENTS.md` and `CLAUDE.md`, replace only the content between the Threadwise markers.
4. Never replace `INDEX.md`, `activeContext.md`, `projectRules.md`, references (including reference files kept in place at adoption), notes, pending findings, or `docs/history/` from templates. If an upstream change affects their structure, apply it by hand and review it.
5. Verify with the checks in [adoption Step 4](adoption.md#step-4-write-and-verify).

## Remove Threadwise

Removal keeps project knowledge readable without Threadwise. Propose every step before acting, and preserve anything you have not decided to delete.

1. Decide what knowledge to keep. Reference documents (`projectbrief.md` and similar, including any kept in place at adoption), curated notes, `projectRules.md`, and `docs/history/` are plain Markdown and remain useful. Keep them by default. Move anything worth keeping to its new home, such as the README, a docs directory, or your agents' instruction files, before deleting anything.
2. Review `memory-bank/pending/`. Curate or discard each finding deliberately.
3. Remove the marked Threadwise block from `AGENTS.md`, and from `CLAUDE.md` if present. Delete either file only if nothing else remains in it.
4. Delete adapter files: `.claude/skills/note-learning/`, `.claude/skills/reconcile-memory/`, `.clinerules/threadwise.md`, `.clinerules/workflows/note-learning.md`, and `.clinerules/workflows/reconcile-memory.md`. Leave other agent configuration, including any `.clinerules/project.md` created at adoption, untouched. Any rule file replaced, and any `CLAUDE.md` whose Memory Bank instructions were removed, at adoption is kept unchanged in `docs/history/`; restoring them is the person's choice, not part of removal.
5. Delete the protocol files: `memory-bank/README.md`, `capture.md`, `reconciliation.md`, `pending/README.md`, `local/.gitignore`, and any local scratch you no longer need. Remove `memory-bank/` only after the knowledge kept in step 1 has been moved.
6. Search for remaining links to removed files and repair them.
7. Review the full diff before committing it through your normal practice.
