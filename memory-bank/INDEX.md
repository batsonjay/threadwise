# Shared memory index

Version: 5
Updated: 2026-12-09

[AGENTS.md](../AGENTS.md) names the startup reads. This index is one of them. The following routes are selective, not a reading list. Do not follow them recursively.

## References

Open a reference only when the task needs that ownership area. Product direction and approved plans are distinct from implemented functionality.

- [Project rules](projectRules.md): mandatory before implementation, tests, documentation edits, or state-changing commands.
- [Project brief](projectbrief.md): WHAT - purpose, audiences, capabilities, and boundaries.
- [Product context](productContext.md): WHY - needs, journeys, constraints, and tradeoffs.
- [System patterns](systemPatterns.md): architecture, state ownership, and invariants.
- [Technology context](techContext.md): tooling, setup, configuration, and verification constraints.
- [Product direction and implementation plan](../docs/Threadwise-project.md): product scope, rationale, phase checkboxes, and handoff guidance when planning or implementing the product.

## Lessons by trigger

No curated lessons exist. Check this section before choosing an approach, and again if scope changes or an initial approach fails. If nothing matches, open no notes. Pending findings are not guidance. Add exactly one recognizable trigger here for each curated note, in this form:

`- When <recognizable planned change, path, or symptom>: [topic](notes/<topic>.md)`

## On-demand procedures

- `note-learning`: [capture](capture.md), only when assessing findings from the current thread.
- `review-history`: [history review](history-review.md), only when a person asks to review past sessions.
- `reconcile-memory`: [reconciliation](reconciliation.md), only for human-invoked curation.
- `cut release vX.Y.Z`: [release procedure](../docs/release.md), only when the human invokes it. Kit checks: `python3 evaluation/check-kit.py`.
- `kit change`: [Kit changes](projectRules.md#kit-changes), for any change under `kit/`, invoked or not.
- `threadwise-update`: [update](threadwise/update.md), only when a person asks to update Threadwise. Here it finds nothing newer: installed copies are ahead of every release.
- `threadwise-uninstall`: [uninstall](threadwise/uninstall.md), only when a person asks to remove Threadwise. It does not apply here; see the install record.

Not startup material: `memory-bank/threadwise/`, and `threadwise-pre-start-archive/` if present, which holds the agent setup from before adoption and is read only by history review, an explicitly invoked uninstall, or an update (its README and file list).
