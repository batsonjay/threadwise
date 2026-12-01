# Adopt Threadwise

Version: 2
Updated: 2026-12-01

This runbook covers new (greenfield) and existing (brownfield) repositories, for exploration or complete adoption, by an individual or a team. Every path uses the same protocol and the same files; they differ only in which optional files you create and how widely you share the result. Read [the method](method.md) first.

Most adoptions are run by a coding agent working in the target repository, with a person approving. A person can also follow the steps by hand. The agent works optimistically: it inventories, tells the person exactly what it is about to do, asks once, and then proceeds. It stops for a separate question only on something it does not recognize.

## Ground rules

- Adopt on a branch, and in a separate worktree if you like. Nothing is committed until the person reviews and commits it, so the whole adoption can be discarded.
- Work only inside the target repository. Do not change global agent settings, personal rule files, or other projects.
- Announce before acting. List every create, insert-block, keep, move, replace, and skip by exact path, then wait for the person's "ok". That "ok" covers only the listed actions.
- Preserve content. Adoption never deletes project knowledge. It inserts marked blocks, keeps recognized files in place, and moves superseded memory files and rules to `docs/history/` unchanged. Anything unrecognized stops adoption for a question (see [collisions](#collisions-and-conflicts)).
- Do not invent project facts. Omit a line or an optional file rather than guessing. Do not copy any person's personal engineering rules into `projectRules.md` unless the project has agreed on them.
- Do not import history. Adoption never reviews past conversations or Git history.
- Version control belongs to the person. Use plain file moves, not `git mv`, because that stages changes. Create a branch only when the person's "ok" explicitly includes it. Never stage, commit, or push.

## Choose a path

| | Exploration | Complete adoption |
|---|---|---|
| Purpose | Try the method with one agent and low commitment | Ongoing use by an individual or team |
| Files | Core protocol, `INDEX.md`, `activeContext.md`, `projectRules.md`, one adapter | Everything in exploration, adapters for every agent in use, and reference routes or starters for each ownership area |
| Sharing | A local branch, or uncommitted | Committed and reviewed like other repository changes |
| Exit | Remove per [maintenance](maintenance.md#remove-threadwise) | Maintain per [maintenance](maintenance.md) |

Exploration upgrades to complete adoption by running this runbook again with the complete path; existing Threadwise files are skipped.

## Step 1: Inventory the target repository

Record what exists before proposing anything. Check, from the repository root:

1. Version control state: current branch and any uncommitted changes. If the branch is the repository's default branch, plan to suggest a new branch in the notice. Do not change anything yet.
2. Agent instruction files: `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.clinerules` (file or directory), `.cursor/rules`, `.github/copilot-instructions.md`, and similar.
3. Memory locations: `memory-bank/`, or any other directory agents use for project memory. Note whether it is an [existing Memory Bank](#existing-memory-bank), and which agents' instructions drive it.
4. Owning documents for each knowledge area: README, architecture or design docs, contributing guide, setup docs, ADRs, product specs.
5. Instructions that conflict with Threadwise, such as "update progress.md after every task" or "read every file in memory-bank".

A greenfield repository typically finds nothing in items 2-5. A brownfield repository usually finds some; that is expected.

Build the inventory as a map from each existing file to its planned outcome (keep, adapt, move, or stop). The map is the review sheet in the notice. After the "ok", once `memory-bank/local/.gitignore` is in place, save it as `memory-bank/local/adoption-map.md`. That directory is ignored by Git, so the map stays local, where later runs on the same checkout use it to recognize files that were kept in place.

## Step 2: Announce the exact changes

Map each template to a destination using [the template list](../templates/README.md). Template paths are relative to their group directory and land at the same path from the target repository root. For each destination, plan one action:

| Destination | When absent | When present |
|---|---|---|
| `AGENTS.md` | Create from `templates/core/AGENTS.md` | Insert the marked block near the top, below the title. Leave all other content unchanged |
| `memory-bank/README.md`, `capture.md`, `reconciliation.md`, `pending/README.md`, `local/.gitignore` | Create from `templates/core/` | If it is already a Threadwise copy, skip. Otherwise stop |
| `memory-bank/INDEX.md`, `projectRules.md`, `notes/.gitkeep` | Create from `templates/project/`, filled in (Step 3) | If it is already a Threadwise copy, or recorded as kept in the adoption map, skip. Otherwise stop |
| `memory-bank/activeContext.md` | Create from `templates/project/`, filled in | Threadwise copy: skip. Existing Memory Bank: [adapt](#existing-memory-bank). Otherwise stop |
| Reference files (`projectbrief.md`, `productContext.md`, `systemPatterns.md`, `techContext.md`) | Create a starter only when no existing document owns that area and the project has facts to record | Keep in place and route to it from `INDEX.md` |
| `CLAUDE.md` (Claude Code) | Create from the adapter | Append the marked import block. Leave existing content unchanged, except Memory Bank instructions, which are [adapted](#existing-memory-bank) |
| `.claude/skills/note-learning/`, `.claude/skills/reconcile-memory/` (Claude Code) | Create from the adapter | Threadwise copy: skip. Otherwise stop |
| `.clinerules/threadwise.md` and `.clinerules/workflows/*.md` (Cline) | Create from the adapter | Threadwise copy: skip. Otherwise stop. A single-file `.clinerules` or an in-repository Memory Bank rule is [adapted](#existing-memory-bank) |

Install adapters only for agents the project actually uses. Other agents that read `AGENTS.md` can follow the shared protocol without an adapter, but only Claude Code and Cline are supported targets so far.

Present the full list as one notice, including kept and skipped items, then ask for "ok". If any entry is a stop, ask that question first and leave it out of the notice until it is resolved. After the "ok", proceed through Steps 3 and 4 without asking again, unless something unlisted turns up.

## Existing Memory Bank

The Memory Bank convention, which originated with Cline and is also widely used with Claude Code, puts `projectbrief.md`, `productContext.md`, `activeContext.md`, `systemPatterns.md`, `techContext.md`, and `progress.md` in `memory-bank/`. It is driven by an instruction, in `.clinerules`, `CLAUDE.md`, or both, telling the agent to read every memory file and update progress after each task. Threadwise reuses those reference file names on purpose, so most of an existing Memory Bank is kept, not replaced. This is the most common brownfield case.

Treat `memory-bank/` as a Memory Bank when it contains at least `projectbrief.md` and `activeContext.md` together with any of the other files above. Files outside that set are unrecognized: list them and ask before the notice. Handle the instructions for whichever agents drive it; install adapters only for the agents the project uses.

| Existing item | Action |
|---|---|
| `projectbrief.md`, `productContext.md`, `systemPatterns.md`, `techContext.md` | Keep in place unchanged and route to each from `INDEX.md`. Do not rewrite or condense them. Adding `Version` and `Updated` lines is optional and listed in the notice if planned |
| `progress.md` | Move unchanged to `docs/history/progress.md`. Route to it from `INDEX.md` as history that is not read at startup |
| `activeContext.md` | Move the old file unchanged to `docs/history/activeContext-YYYY-MM-DD.md`. Write a new short `activeContext.md` from the template, drafting its focus from the old file's current-focus section. Show the draft in the completion report for correction |
| An in-repository Memory Bank rule, such as `.clinerules/memory-bank.md` | Move it unchanged to `docs/history/<name>-YYYY-MM-DD.md` and install `.clinerules/threadwise.md` in its place. Summarize what the old rule said in the notice. If it also contains unrelated project instructions, copy those verbatim to `.clinerules/project.md` so they stay in force |
| `.clinerules` as a single file | Move it unchanged to `docs/history/clinerules-YYYY-MM-DD.md` and create a `.clinerules/` directory. Copy any instructions other than the Memory Bank rule verbatim to `.clinerules/project.md`, then add the Threadwise adapter files |
| Memory Bank instructions in `CLAUDE.md` (or a file it imports) | Save the original file unchanged to `docs/history/CLAUDE-YYYY-MM-DD.md` (or `<name>-YYYY-MM-DD.md`), then remove only those instructions from the live file and add the marked import block. Quote the removed text in the notice. Keep all other content unchanged |
| The Memory Bank rule in global Cline settings | Leave it untouched. The notice says that `.clinerules/threadwise.md` overrides it for this repository only |
| Memory instructions in personal Claude Code memory (`~/.claude/CLAUDE.md`, `CLAUDE.local.md`, or similar) | Leave them untouched. Claude Code loads them alongside the repository's instructions rather than letting the repository override them, so the notice tells the person that a conflicting personal instruction there should be adjusted by them |

If any destination under `docs/history/` already exists, stop and ask rather than overwriting it.

Example notice for a project that uses both agents (paths vary; omit lines for agents the project does not use):

```text
This repository has a Memory Bank, driven by .clinerules/memory-bank.md and by CLAUDE.md. I'm about to convert it to Threadwise:

- Branch: you're on main. I suggest creating threadwise-adoption first; say so if you want me to.
- Keep in place and route from INDEX.md: projectbrief.md, productContext.md, systemPatterns.md, techContext.md
- Move unchanged: memory-bank/progress.md -> docs/history/progress.md
- Move unchanged: memory-bank/activeContext.md -> docs/history/activeContext-2026-12-01.md, then write a short new activeContext.md (draft shown when done)
- Cline: .clinerules/memory-bank.md (read all memory files, update progress after each task) moves unchanged to docs/history/memory-bank-2026-12-01.md; .clinerules/threadwise.md takes its place
- Claude Code: save CLAUDE.md unchanged to docs/history/CLAUDE-2026-12-01.md, remove its two Memory Bank lines ("Read every file in memory-bank/ at session start", "Update progress.md when a task is done"), append the @AGENTS.md block, keep everything else
- Create: AGENTS.md, memory-bank/README.md, INDEX.md, projectRules.md, capture.md, reconciliation.md, pending/, notes/, local/, and adapters for the agents in use (.clinerules/workflows/..., .claude/skills/...)
- Not touched: your global Cline settings (the new repository rule overrides them here only) and your personal Claude Code memory (it is not overridden; adjust any memory instructions there yourself if they conflict)
- Nothing is staged or committed. You review the diff and commit.

ok?
```

## Step 3: Fill project-owned files

Fill placeholders only with facts the person supplies or that existing documents state. Leave nothing to inference.

- `INDEX.md`: For each ownership area, route to the existing owning document found in Step 1, including reference files kept in place. Use a Threadwise starter only where nothing owns the area and there is something to write. Delete reference lines for areas with no owner. Add a line for anything moved to `docs/history/`, marked as history not read at startup. Start with no lesson triggers.
- `projectRules.md`: Record who may approve findings and curation, the version-control operations agents may perform, other authoritative instruction files, and the note budget. Route to existing build and test documentation instead of copying it. For a team, approval is usually "the developer working with the agent", while committed memory changes follow normal review. For an individual, it is that person.
- `activeContext.md`: One or two sentences of current focus that the person directs, or "No current focus recorded." When converting an existing Memory Bank, draft it from the old file's current-focus section and show the draft in the completion report. Include branch and date.
- Remove every `{{...}}` placeholder. A starter file that cannot be filled honestly should not be created.

## Step 4: Write and verify

After the "ok", make the announced changes and save the adoption map. Then verify:

1. Every announced path exists and nothing unannounced changed. With Git, `git status` and `git diff` show only the announced creations, insertions, moves, and replacements.
2. Pre-existing content in `AGENTS.md`, `CLAUDE.md`, and other touched files is byte-for-byte unchanged outside the inserted block, except for announced removals of Memory Bank instructions, whose originals are saved in `docs/history/`. Kept reference files are unchanged apart from any announced `Version` and `Updated` lines. Moved files are byte-for-byte identical at their new paths. `.clinerules/project.md`, if created, contains only verbatim excerpts of the original rule file.
3. No `{{` placeholder remains in the adopted files.
4. Every link in `AGENTS.md`, `memory-bank/`, and the adapters resolves within the repository.
5. `memory-bank/local/` is ignored: a test file created there does not appear in `git status`. Delete the test file afterward.
6. No example content from Threadwise's `examples/` directory was copied.
7. Start a fresh session in each installed agent and ask what it read at startup. It should name the startup set and not list every memory file. Ask an unrelated question to confirm it does not load notes, pending findings, or `docs/history/`.

End with a completion report: what changed, any drafted text the person should check (such as a new `activeContext.md`), the verification results, and a reminder that nothing is staged or committed.

## Collisions and conflicts

Recognized situations, such as an [existing Memory Bank](#existing-memory-bank), are handled in the notice. Stop and ask a separate question, before the notice or mid-run, when any of these occur. Do not resolve them by assumption:

- A destination path exists with content Threadwise does not recognize.
- An existing instruction contradicts the protocol in a way the Memory Bank handling does not cover, for example an instruction in `AGENTS.md` or an unsupported agent's rules to log progress after every task or write lessons without approval.
- An existing `memory-bank/` belongs to a different system.
- A move destination under `docs/history/` already exists.

Options to offer:

- **Keep and route:** Leave the existing file authoritative and route to it from `INDEX.md` (suitable for existing briefs and architecture docs).
- **Move to history:** Move the file unchanged to `docs/history/` and route to it as history.
- **Change the existing instruction:** The person edits or removes the conflicting rule, or approves a specific edit. Adoption never does this silently, and never touches global or personal settings.
- **Defer:** Skip that destination and list it as an open item in the completion report.

Adoption never deletes project knowledge. Superseded memory files and rules go to `docs/history/` unchanged.

## Repeat runs

Running this runbook again is safe. Destinations that are already Threadwise copies are skipped, marked blocks already present are not inserted twice, and project-owned files are never refilled. Reference files kept in place are recognized from `memory-bank/local/adoption-map.md` on the same checkout, or from their routes in `INDEX.md` on a fresh clone. Files already in `docs/history/` are left alone. Use repeat runs to add an adapter for a newly adopted agent, to move from exploration to complete adoption, or to check an installation. To apply upstream template changes, follow [manual updates](maintenance.md#update-from-upstream).

## After adoption

- Use agents normally. Say `note-learning` after a costly mistake or investigation, and `reconcile-memory` when pending findings accumulate. See [maintenance](maintenance.md).
- Team members do not need to install anything. The files ride with the repository; each person's agent reads them on startup.

