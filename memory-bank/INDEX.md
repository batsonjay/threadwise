# Shared memory index

Version: 3
Updated: 2026-12-08

Read with [AGENTS.md](../AGENTS.md), [the contract](README.md), and [working context](activeContext.md) at startup. The following routes are selective, not a reading list. Do not follow them recursively.

## References

Open a reference only when the task needs that ownership area. Product direction and approved plans are distinct from implemented functionality.

- [Project brief](projectbrief.md): WHAT - purpose, audiences, capabilities, and boundaries.
- [Product context](productContext.md): WHY - needs, journeys, constraints, and tradeoffs.
- [System patterns](systemPatterns.md): architecture, state ownership, and invariants.
- [Technology context](techContext.md): tooling, setup, configuration, and verification constraints.
- [Project rules](projectRules.md): mandatory before implementation, tests, documentation edits, or state-changing commands.
- [Product direction and implementation plan](../docs/Threadwise-project.md): product scope, rationale, phase checkboxes, and handoff guidance when planning or implementing the product.

## Lessons by trigger

No curated lessons exist. Check this section before choosing an approach, and again if scope changes or an initial approach fails. If nothing matches, open no notes. Pending findings are not guidance. Historical review does not by itself authorize notes. Add exactly one recognizable trigger here for each approved curated note.

## On-demand procedures

- `note-learning`: [capture](capture.md), only when assessing findings.
- `reconcile-memory`: [reconciliation](reconciliation.md), only for human-invoked curation.
- Familiar memory-update aliases: [command routing](README.md#command-routing). They do not load the full bank, append progress, or rotate history.
- `cut release vX.Y.Z`: [release procedure](../docs/release.md), only when the human invokes it. Kit checks: `python3 evaluation/check-kit.py`.
