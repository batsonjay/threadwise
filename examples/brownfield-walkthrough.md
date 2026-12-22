# Brownfield walkthrough (synthetic)

Version: 5
Updated: 2026-12-22

> **Synthetic example.** The project, people, files, and lesson below are invented to illustrate the runbooks. Do not copy them into a real repository.

## The fictional repository

`parcelkit` is a small shipping-label service maintained by two developers who use Claude Code and Cline. Before adoption it contains `README.md`, `docs/architecture.md`, `CONTRIBUTING.md` (with test commands), and a `CLAUDE.md` with three lines of project conventions. It has no `AGENTS.md` and no `memory-bank/`.

## Inventory and notice

One developer creates an `adopt-threadwise` branch, unzips the kit at the repository root, and in a fresh session says `Adopt Threadwise using threadwise-kit/runbooks/adopt.md`. The inventory finds `CLAUDE.md` with three project conventions and no memory instructions, a `.claude/settings.json` with permissions, architecture in `docs/architecture.md`, setup and tests in `CONTRIBUTING.md`, and no memory bank or name clashes, so nothing needs a separate question. The agent's notice lists:

| Path | Action |
|---|---|
| `CLAUDE.md` | Copy the original to `threadwise-pre-start-archive/originals/CLAUDE.archived.md`; nothing to remove; append the marked `@AGENTS.md` block |
| `.claude/settings.json`, `docs/`, `CONTRIBUTING.md`, `README.md` | Keep unchanged |
| `threadwise-pre-start-archive/` | Create the README |
| `memory-bank/threadwise/` | Create the install record and the update and uninstall procedures |
| `AGENTS.md` | Create from the core template |
| `memory-bank/` protocol files, `pending/`, `local/` | Create from core templates |
| `memory-bank/INDEX.md` | Create; route architecture to `docs/architecture.md` and technology to `CONTRIBUTING.md` |
| `memory-bank/projectbrief.md` | Draft from the README's usage section, marked for review; the developers supply the boundaries |
| `memory-bank/projectRules.md`, `activeContext.md`, `notes/.gitkeep` | Create and fill |
| `productContext.md`, `systemPatterns.md`, `techContext.md` | Omit; existing documents own these areas or there is nothing to record |
| `.claude/skills/...` | Install the five shared command routes from core |
| `.clinerules/threadwise.md` | Install the Cline precedence rule |
| `threadwise-kit/` | Delete at the end |

The developer replies "ok", and the agent makes those changes without further questions. The filled `projectRules.md` says either developer may approve findings, agents may only inspect Git, and memory changes go through the team's usual pull request. It also lists `CLAUDE.md` as another authoritative instruction file, so Cline sessions read its three conventions too. The developer starts a fresh session, reviews the diff, and commits.

## Seeding from history

With the adoption commit on the branch, the developer runs `review-history` in a fresh session with the strongest available model. The agent proposes their Claude Code session store for this repository and their Cline task store, and the developer confirms both. The archive holds only the old `CLAUDE.md`, whose content is still live, so the archive review finds nothing and is marked done. Across eight months of sessions, nothing qualifies. The agent says so once and reports coverage per source. No files are written.

The team merges the branch through its usual pull request. The second developer pulls and runs `review-history` on their own machine; it skips the archive because it is already marked done. Again nothing qualifies. Neither result is a failure: the next stage simply starts empty.

## One learning cycle

Weeks later, an agent spends an hour chasing a label-rendering failure. The real cause is a carrier sandbox that rejects postal codes with spaces, a quirk not documented anywhere. After the fix, the developer says `note-learning`.

The agent proposes one candidate:

- Finding: The carrier sandbox rejects postal codes containing spaces, though production accepts them.
- When it matters: Sandbox label requests fail with a generic validation error.
- Do differently: Strip spaces from postal codes in sandbox fixtures before suspecting rendering code.

It also notes a better home: `CONTRIBUTING.md`'s sandbox section. The developer approves the finding, and it is written to `memory-bank/pending/2026-01-15-sandbox-postal-codes.md`.

At the next `reconcile-memory`, the agent checks current sources and recommends documenting the quirk in `CONTRIBUTING.md` instead of creating a note. The developer approves. The agent proposes that documentation edit, and the processed pending file is removed after the edit is approved. No note is created, and the index stays unchanged.

A different lesson, one with no natural home in project documentation, would instead become `memory-bank/notes/<topic>.md` with a single matching trigger line in `INDEX.md`.
