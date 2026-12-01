# Existing Cline Memory Bank walkthrough (synthetic)

Version: 1
Updated: 2026-12-01

> **Synthetic example.** The project, person, files, and content below are invented to illustrate the runbooks. Do not copy them into a real repository.

## The fictional repository

`tidepool` is a one-person tide-chart app. Its owner uses Cline with the common Memory Bank setup. Before adoption it contains:

- `memory-bank/projectbrief.md`, `productContext.md`, `systemPatterns.md`, `techContext.md`: accurate and maintained.
- `memory-bank/activeContext.md`: 180 lines, mostly a running log, with a "Current focus" section at the top.
- `memory-bank/progress.md`: 400 lines of completed-work history.
- `.clinerules` as a single file: the Memory Bank rule ("read ALL memory bank files at the start of every task", "update progress.md after significant changes") followed by two project conventions about date handling.
- No `AGENTS.md`, no `CLAUDE.md`.

The owner asks Cline to adopt Threadwise using the adoption runbook, on `main`.

## Inventory and notice

The agent recognizes a Cline Memory Bank: `projectbrief.md` and `activeContext.md` with the standard companions, and no unrecognized files. `docs/history/` does not exist. It sends one notice:

```text
This repository has a Cline Memory Bank. I'm about to convert it to Threadwise:

- Branch: you're on main. I suggest creating threadwise-adoption first; say so if you want me to.
- Keep in place and route from INDEX.md: projectbrief.md, productContext.md, systemPatterns.md, techContext.md
- Move unchanged: memory-bank/progress.md -> docs/history/progress.md
- Move unchanged: memory-bank/activeContext.md -> docs/history/activeContext-2026-01-20.md, then write a short new activeContext.md (draft shown when done)
- .clinerules is a single file. Move it unchanged to docs/history/clinerules-2026-01-20.md, recreate .clinerules/ as a directory, copy the two date-handling conventions verbatim to .clinerules/project.md, and install .clinerules/threadwise.md in place of the Memory Bank rule (read all files, update progress)
- Create: AGENTS.md, memory-bank/README.md, INDEX.md, projectRules.md, capture.md, reconciliation.md, pending/, notes/, local/, .clinerules/workflows/note-learning.md, reconcile-memory.md
- Not touched: your global Cline settings. The new repository rule overrides them here only.
- Nothing is staged or committed. You review the diff and commit.

ok?
```

The owner replies "ok, and create the branch."

## What the agent does

It creates `threadwise-adoption`, makes exactly the listed changes, and saves the inventory to `memory-bank/local/adoption-map.md`. `INDEX.md` routes to the four kept reference files and lists `docs/history/` as history not read at startup. `projectRules.md` names the owner as approver, records that agents may only inspect Git, and routes to `.clinerules/project.md` as another authoritative instruction file.

It verifies that the four reference files and the three moved files are byte-for-byte unchanged, that `.clinerules/project.md` holds only verbatim excerpts of the old `.clinerules`, that no placeholders remain, that links resolve, and that `local/` is ignored.

## Completion report

The report lists the changes and verification results, and shows the drafted working context for correction:

```markdown
Branch: threadwise-adoption | 2026-01-20
Source: drafted at adoption from the previous working context's "Current focus" section; owner to confirm.

Current focus: offline caching of tide tables.
```

The owner corrects one word, starts a fresh Cline session, and confirms it reads only the startup set. The owner then reviews the diff and commits it.
