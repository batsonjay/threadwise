# Brownfield walkthrough (synthetic)

Version: 2
Updated: 2026-12-01

> **Synthetic example.** The project, people, files, and lesson below are invented to illustrate the runbooks. Do not copy them into a real repository.

## The fictional repository

`parcelkit` is a small shipping-label service maintained by two developers who use Claude Code and Cline. Before adoption it contains `README.md`, `docs/architecture.md`, `CONTRIBUTING.md` (with test commands), and a `CLAUDE.md` with three lines of project conventions. It has no `AGENTS.md` and no `memory-bank/`.

## Inventory and notice

One developer asks an agent to adopt Threadwise on a new `adopt-threadwise` branch. The inventory finds `CLAUDE.md` (existing content), architecture in `docs/architecture.md`, setup and tests in `CONTRIBUTING.md`, and no memory bank or conflicting memory instructions, so nothing needs a separate question. The developers choose complete adoption. The agent's notice lists:

| Path | Action |
|---|---|
| `AGENTS.md` | Create from core template |
| `memory-bank/README.md`, `capture.md`, `reconciliation.md`, `pending/README.md`, `local/.gitignore` | Create from core templates |
| `memory-bank/INDEX.md` | Create; route architecture to `docs/architecture.md` and technology to `CONTRIBUTING.md` |
| `memory-bank/projectbrief.md` | Create; the README describes usage but not boundaries, and the developers supply those |
| `memory-bank/projectRules.md`, `activeContext.md`, `notes/.gitkeep` | Create and fill |
| `productContext.md`, `systemPatterns.md`, `techContext.md` | Skip; existing documents own these areas or there is nothing to record |
| `CLAUDE.md` | Append the marked `@AGENTS.md` block; keep the three existing lines |
| `.claude/skills/...`, `.clinerules/threadwise.md`, `.clinerules/workflows/...` | Create from adapters |

The developer replies "ok", and the agent makes those changes without further questions. The filled `projectRules.md` says either developer may approve findings, agents may only inspect Git, and memory changes go through the team's usual pull request. It also lists `CLAUDE.md` as another authoritative instruction file, so Cline sessions read its three conventions too. The completion report lists the changes and verification results; the developer reviews the diff and opens the usual pull request.

## One learning cycle

Weeks later, an agent spends an hour chasing a label-rendering failure. The real cause is a carrier sandbox that rejects postal codes with spaces, a quirk not documented anywhere. After the fix, the developer says `note-learning`.

The agent proposes one candidate:

- Finding: The carrier sandbox rejects postal codes containing spaces, though production accepts them.
- When it matters: Sandbox label requests fail with a generic validation error.
- Do differently: Strip spaces from postal codes in sandbox fixtures before suspecting rendering code.

It also notes a better home: `CONTRIBUTING.md`'s sandbox section. The developer approves the finding, and it is written to `memory-bank/pending/2026-01-15-sandbox-postal-codes.md`.

At the next `reconcile-memory`, the agent checks current sources and recommends documenting the quirk in `CONTRIBUTING.md` instead of creating a note. The developer approves. The agent proposes that documentation edit, and the processed pending file is removed after the edit is approved. No note is created, and the index stays unchanged.

A different lesson, one with no natural home in project documentation, would instead become `memory-bank/notes/<topic>.md` with a single matching trigger line in `INDEX.md`.
