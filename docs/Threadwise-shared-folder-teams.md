# Exploration: Threadwise for multi-vendor teams without a shared (git) repository

Version: 1
Updated: 2026-12-20

## Purpose

This note explores whether Threadwise can help a team whose members use several frontier-model vendors (for example Claude Teams, ChatGPT and Gemini) and who share work through a cloud folder such as Dropbox or Google Drive rather than a Git repository. It records analysis and open questions. It does not change the approved scope, which remains owned by the [product direction and implementation plan](Threadwise-project.md), and it authorizes no kit change.

## The problem is the same

Such a team has Threadwise's core problem. Each vendor's built-in memory (Claude memory, ChatGPT memory, Gemini saved info) is siloed by person and by vendor, so users must re-explain common knowledge to every tool, and corrections one person makes to the common knowledge never reach another person's agent. Threadwise's stance - that an agent's personal memory is local scratch, not shared authority - applies directly.

They may also have repeated, extractable mistakes. In knowledge work these tend to be cheaper per occurrence but more frequent and spread across people: wrong company facts, tone or brand corrections, misuse of a template, the same error in a shared spreadsheet. History review already allows recurrence to meet the cost bar cumulatively; for this audience that would be the usual case.

## The deciding questions

The vendor mix matters less than three questions about the work itself, plus one about the tools:

1. What is the team working on together?
2. Where does that work product live?
3. Who edits the same documents, and how often (the expected collision rate)?
4. Which members use a local agent with file access, and which use only a browser chat?

Threadwise is repository-owned because, for coding teams, the repository is where the work lives. The general principle is that memory lives next to the work. The first two questions locate the memory; the third decides whether the team needs Git; the fourth decides which members Threadwise can support at all.

## The mounted cloud folder

If the work lives in a cloud folder synced to every member's machine, and paths inside documents are stated relative to the project root, then for local agents (Claude Code, Cowork, Grok Build, Codex CLI, Gemini CLI, and others that read `AGENTS.md`-style files) the folder behaves like a repository without Git. Startup discovery works again: `AGENTS.md` at the root, `memory-bank/` reached by relative links. Relative-to-root paths are already Threadwise's convention.

Mounting the folder at the same path on every machine (for example `~/Dropbox/ProjectHome`) is desirable but cannot be guaranteed: newer Dropbox clients on macOS place the folder under `~/Library/CloudStorage/`, and Windows paths differ. Relative-to-root is the real invariant. An identical mount path still helps history review, which attributes sessions to a project by their recorded working directory; identical paths make that attribution work across machines without a list of former paths.

Members who use only browser chat (claude.ai, ChatGPT, Gemini on the web) cannot see the mounted folder. Workarounds exist, but none is adequate. A startup card pasted into each vendor's project instructions, plus a flattened digest of the memory that a steward regenerates and uploads to each vendor's project knowledge, depends on manual upkeep and drifts between uploads. Reading the shared folder live through each vendor's Drive or Dropbox connector depends on the model choosing to make that call, with unknown reliability per vendor. Either way, selective discovery is lost and capture becomes copy-and-paste. This exploration therefore concludes that browser-only members cannot be effectively supported: Threadwise for this audience assumes a local agent with access to the folder.

## When two people change the same file

When two people change the same file at about the same time, Dropbox and Google Drive cannot combine their changes. One version is saved, and the other becomes a separate "conflicted copy" that someone has to notice and merge by hand. AI agents make this more likely than you might expect: an agent rewrites a whole file in seconds, so two people's agents working on the same file can collide even on a team where people rarely do.

Coding tools like Git are built to handle such collisions for plain text files, but non-coder teams are likely to need substantial assistance and training to use Git, unless an agent handles it for them, as described below.

Use this table to judge where your team's shared work is best kept. The paragraph after it explains how Threadwise fits each case.

| How your team works on shared files | Where to keep the work |
|---|---|
| Each document has one owner, or two people rarely change the same one | The shared cloud folder alone. Dropbox and Drive keep earlier versions of each file, so a bad change can be undone. |
| Several people write or edit the same document at the same time | Google Docs or Notion for those documents, because they merge everyone's edits as they happen. Link them from the shared folder. |
| Changes often span several files at once, need someone's review before they take effect, or people want to try alternatives side by side | Git. It records every change, merges edits made at the same time, and supports review, but someone has to be comfortable running it. |

Threadwise's own files rarely collide, whichever row describes your team. Each lesson someone proposes goes into its own file, and one person you choose, the steward, folds approved lessons into the shared list. So the team's memory can live comfortably in the shared folder even if your other work belongs in Docs or Git.

If your work points to Git but nobody on the team uses it, an AI agent in a browser chat cannot fill the gap, because it has no way to run Git there. An agent running on someone's own computer can. A workable arrangement is for the steward to use such an agent to keep the shared memory, while everyone else's agents only read it.

## Where conversations live

History review reads transcripts on the local machine. Local agents keep them there, so history review works for them as it does now. Browser chat transcripts live on vendor servers and are out of scope for this exploration; reviewing them belongs to a possible later "Threadwise for non-coders".

Chat histories are far more personal than coding sessions, so review must stay per person and private, and nothing from it may be placed in the shared folder.

## Git assumptions in the kit

Most Git references in `kit/templates/` already tolerate its absence ("branch or none", "SHA or none", read-only inspection "when Git exists"). The real dependencies, found by searching the templates on 2026-12-20:

1. `memory-bank/local/` is kept per machine only by its `.gitignore` ([dot-gitignore.tmpl](../kit/templates/core/memory-bank/local/dot-gitignore.tmpl)). A sync client ignores `.gitignore`, so each person's history-review state would sync to the whole team. Their transcripts are not stored there, but their review records are. This is the one gap that must be solved, for example with Dropbox's folder-ignore attribute (Drive has no clean equivalent) or by moving that state outside the project folder.
2. Uninstall restores originals from Git history when the pre-start archive has been deleted ([archive README template](../kit/templates/archive/README.md.tmpl)). Without Git, the archive must never be deleted.
3. History review, uninstall, and adoption ask the person to commit or to review through existing practice. Without Git these need alternative wording such as "the steward checks the folder's version history".
4. A `.git` directory must never live inside a synced folder, because sync clients can corrupt repositories. A team that later adopts Git moves the repository out of the synced folder.

## Adopting and updating without Git

Adoption could start from a simple web page with one download button and a short "put it here, then say this to your agent" step, so non-coders never need to find their way around GitHub. An agent on someone's own computer still runs the adoption runbook.

Updates largely work already. `threadwise-update` reads releases over plain HTTPS without signing in, and falls back to a zip the person downloads by hand. Two things change without Git. Its check that `git status` does not list the downloaded kit needs a replacement. More importantly, a branch is what normally keeps an update private until it is done, gives a diff to review, and makes it easy to undo; a shared folder has none of that, and a half-finished update syncs to every teammate as it happens.

A staged copy can stand in for the branch. The update procedure already limits what it may write: the Threadwise protocol files, the marked blocks in `AGENTS.md` and `CLAUDE.md`, and the adapter files. Only that set needs copying, not the team's work. The steward copies it to local disk outside the synced folder, keeps a second copy as a backup, applies the update there, reviews the differences, and copies the result back. Copying back is not atomic, but it takes seconds.

Only one person should update at a time. When the steward starts an update, the procedure can place a sentinel file in `memory-bank/` saying who started it and when. Another member's update stops when it finds the file, and the steward's update removes it on finishing. Sync takes a moment to deliver the file, so two people starting within seconds of each other could both miss it; and an interrupted update leaves the file behind, so the procedure needs a way to clear a stale one. Teammates' agents could also check for the file at startup and warn that an update is in progress.

Separate runbooks for Git and non-Git projects look unnecessary. Most steps are the same either way, so the runbooks can detect whether the project uses Git and, where the steps differ, say what to do in each case. This may not hold once the work is done in detail.

## Provisional conclusion

For a team whose work lives in a shared cloud folder and whose members mostly use local agents, Threadwise is close to usable as is. It would need a no-Git adoption path, a fix for `local/`, and collision guidance that answers "do you need Git?". Browser-only members cannot be effectively supported. A team in the third row of the table in [When two people change the same file](#when-two-people-change-the-same-file) should be told plainly to use Git, possibly operated by a steward's local agent.

This would be a variant of the current project rather than a change to it: the same contract, capture criteria, and pending-to-reconciliation lifecycle, with a different store and loading path. A small remote MCP server is the one route that might bring browser chat into scope, but it crosses the current "no hosted service" boundary. Whether to pursue any of this is a decision about the project's direction.

## Open questions and next steps

- Ask sample potential adopters the four deciding questions above.
- Choose a mechanism to keep `memory-bank/local/` from syncing, and test it on Dropbox and Drive.
- Decide whether notes need an "applies to" scope (one vendor or all), since different models fail differently.
- Test whether a sentinel file in a synced folder arrives quickly enough to prevent two updates at once, and how a stale one should be cleared.
