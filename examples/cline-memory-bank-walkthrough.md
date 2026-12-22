# Existing Cline Memory Bank walkthrough (synthetic)

Version: 4
Updated: 2026-12-22

> **Synthetic example.** The project, person, files, and content below are invented to illustrate the runbooks. Do not copy them into a real repository.

## The fictional repository

`tidepool` is a one-person tide-chart app. Its owner uses Cline with the common Memory Bank setup. Before adoption it contains:

- `memory-bank/projectbrief.md`, `productContext.md`, `systemPatterns.md`, `techContext.md`: accurate and maintained.
- `memory-bank/activeContext.md`: 180 lines, mostly a running log, with a "Current focus" section at the top.
- `memory-bank/progress.md`: 400 lines of completed-work history.
- `.clinerules` as a single file: the Memory Bank rule ("read ALL memory bank files at the start of every task", "update progress.md after significant changes") followed by two project conventions about date handling.
- No `AGENTS.md`, no `CLAUDE.md`.

The owner unzips the kit at the repository root, starts a fresh Cline session on `main`, and says `Adopt Threadwise using threadwise-kit/runbooks/adopt.md`.

## Inventory and notice

The agent confirms `git status` does not list `threadwise-kit/`, recognizes a Cline Memory Bank, and finds no clashing workflow names. Because the old bank is archived whole rather than kept, its quality does not matter. It sends one notice:

```text
This repository has a Cline Memory Bank. I'm about to convert it to Threadwise:

- Branch: you're on main. I suggest creating adopt-threadwise first; say so if you want me to.
- Archive whole, unchanged: memory-bank/ -> threadwise-pre-start-archive/originals/memory-bank/
- .clinerules is a single file: move it to threadwise-pre-start-archive/originals/dot-clinerules, create a .clinerules/ directory, and copy its two date-handling conventions verbatim to .clinerules/carried-over.md. Its Memory Bank rule ("read ALL memory bank files...", "update progress.md...") is not carried over.
- Create: threadwise-pre-start-archive/README.md; AGENTS.md and a root CLAUDE.md import; a clean memory-bank/ (contract, index, rules, working context, capture, history review, reconciliation, pending/, notes/, local/, and threadwise/ with the install record, update, and uninstall); .clinerules/threadwise.md; five shared skills under .claude/skills/ (note-learning, review-history, reconcile-memory, threadwise-update, threadwise-uninstall)
- Draft from current code and README only: techContext.md (marked for your review). Other reference areas: nothing current to state, so omitted.
- Delete threadwise-kit/ at the end.
- Not touched: your global Cline settings. The new repository rule overrides them here only.
- What is your current focus, if you want one recorded?
- Nothing is staged or committed. ok?
```

The owner replies "ok, and create the branch. Focus: offline caching of tide tables."

## What the agent does

It creates `adopt-threadwise`, archives first (checking each copy with `cmp`), then installs and fills. `projectRules.md` names the owner as approver, records that agents may only inspect Git, and lists `.clinerules/carried-over.md` as remaining authoritative. `INDEX.md` routes technology to the drafted `techContext.md` and setup to the README. The install record, `memory-bank/threadwise/install.md`, records every archive mapping and created file. Verification confirms no placeholders, no inert names among installed files, no live names inside the archive, resolving links, and an ignored `local/`.

The report shows the drafted `techContext.md` for correction and tells the owner to start a fresh session. The owner fixes one line, confirms the fresh session reads only the startup set, reviews the diff, and commits.

## Seeding from history

In a new session with the strongest available model, the owner says `review-history`. The agent proposes the Cline task store it found for this repository, covering 14 months, and the owner confirms. The archive has not yet been reviewed, and the owner agrees to review it.

Most sessions yield nothing. The agent proposes two candidates. The first: three separate sessions lost time because tide-station timestamps are local standard time all year, not daylight time. The archived `progress.md` also mentions this, and no current document does. The second is from the archive: the old `.clinerules` date conventions, which are already carried over, so the agent recommends no action. The owner approves the first as a pending finding and agrees no action is needed for the second. The agent marks the archive review done and reports per-source coverage. The owner commits the pending file, then later runs `reconcile-memory`, which adds the timestamp convention to `techContext.md` rather than creating a note.
