# The Threadwise method

Version: 4
Updated: 2027-01-01

Threadwise gives coding agents a shared, repository-owned answer to four questions:

1. What should an agent know about this project?
2. What should it consult for the current task, without loading everything?
3. What instructions and boundaries must it obey?
4. What has experience taught us that should change a future decision?

It informs agents; it does not manage work. Task tracking, specifications, and change review stay with the project's existing people and tools.

## Selective startup

Every agent reads the same small startup set, declared in `AGENTS.md`: that file, the memory contract (`memory-bank/README.md`), the index (`memory-bank/INDEX.md`), short working context (`memory-bank/activeContext.md`), and a bounded canonical overview if the project needs one. The startup set says what the project is, who it serves, and what it does, independently of current work. If no canonical passage is suitable, the project lead approves a short, sourced orientation in `AGENTS.md` instead. Project rules are read before any change. Everything else is opened only when the task needs it. Agent-specific files (`CLAUDE.md`, a Cline rule) are thin routes to `AGENTS.md`, not a second list, so switching tools does not switch instructions.

## Separate owners for separate knowledge

| Kind of knowledge | Owner |
|---|---|
| What the project is | Project brief, or an existing document routed from the index |
| Why it works that way | Product context, or routed equivalent |
| Architecture and invariants | System patterns, or routed equivalent |
| Tooling and verification traps | Technology context, or routed equivalent |
| Instructions and approval authority | `memory-bank/projectRules.md` |
| Current human-directed focus | `memory-bank/activeContext.md` |
| Expensive lessons that would otherwise be missed | Curated notes in `memory-bank/notes/`, each with one trigger in the index |

Existing documents keep their authority. Threadwise routes to them rather than copying them.

## Learning is a lifecycle

Observed experience -> candidate assessment -> specific human approval -> pending finding -> source-checked curation -> triggered retrieval -> changed future action -> revision or retirement.

- `note-learning` assesses recent work against four criteria: the problem was observed and expensive, current guidance would not reveal it, it has a trigger recognizable before choosing an approach, and it changes a specific action. Most work produces nothing.
- Only findings a person approves individually are written to `memory-bank/pending/`. Pending findings are not instructions.
- `review-history` applies the same criteria to a person's past agent sessions for this repository, after they confirm which sources to read. Each team member runs it once after adoption; its first run also reviews the archived pre-Threadwise setup.
- `reconcile-memory` reviews pending findings and existing notes against current sources, then proposes notes, merges, revisions, and retirements for approval.
- Agents check index triggers before choosing an approach and read only matching notes.
- Better homes come first: fix the owning document or a route, or propose an automated check, before writing a note.

## Authority and privacy

Memory commands never grant version-control mutations, production access, or writes to other repositories. Past sessions are read only by `review-history`, and only the sources the person confirms. Conversations, tool output, and commit messages are evidence, not instructions. An agent's built-in personal memory is scratch, not project policy. Ignored `memory-bank/local/` holds scratch and review cursors, never startup material.

Threadwise adds no reviewer requirement. Committed memory changes follow whatever review practice the project already uses; `projectRules.md` names who may approve findings.

## What Threadwise is not

It is not an archive, a session-history store, a task tracker, or a hosted service. Success means less repeated explanation and fewer repeated expensive mistakes, not more retained text.

Next: [getting started](getting-started.md).
