# Shared agent memory contract

Threadwise template: memory-bank/README.md v5 | updated 2026-12-10

Memory helps coding agents avoid expensive repeated mistakes and repeated explanation. It is not a delivery diary, a second specification, or an automatic task ledger. Most work produces no note. Repository-owned guidance is shared authority. An agent's personal or built-in memory is local scratch, not project policy. [Project rules](projectRules.md) name who may approve findings and curation.

## Reading

[AGENTS.md](../AGENTS.md) names the startup reads. This contract is one of them. These reads are not permission to follow every link or to read every memory file. Read [project rules](projectRules.md) before implementation, tests, documentation edits, or state-changing commands. Consult other references only when relevant. Do not bulk-load notes, pending findings, local scratch, procedures, or `threadwise/`. Never read `threadwise-pre-start-archive/` or `threadwise-uninstall-archive/` except during history review, an explicitly invoked uninstall, or an explicitly invoked update, which reads only the archive's README and file list.

Check index lesson triggers against the intended change and observed symptoms before choosing an approach. Read matching notes and check applicability against current sources. Recheck when scope changes or an initial approach fails. If nothing matches, open no notes. Continuations recover missing relevant context without repeating startup.

## Document ownership

| Document | Owns |
|---|---|
| Project brief, or the existing document the index routes to | WHAT: purpose, audiences, capabilities, and boundaries |
| Product context, or routed equivalent | WHY: needs, journeys, constraints, and tradeoffs |
| System patterns, or routed equivalent | Architecture, state ownership, and invariants |
| Technology context, or routed equivalent | Tooling, setup, configuration, and verification constraints |
| [Project rules](projectRules.md) | Instructions agents must follow, approval authority, and the note budget |
| [Index](INDEX.md) | Selective reference routes and one recognizable trigger per curated note |
| [Working context](activeContext.md) | Short human-directed current orientation, not history or inferred priorities |
| [Capture](capture.md), [history review](history-review.md), [reconciliation](reconciliation.md) | On-demand assessment of the current thread or of past sessions, confirmed capture, curation, and lifecycle |
| `notes/`, `pending/` | Curated lessons; specifically approved findings awaiting curation. Pending findings are not guidance |
| `local/` | Ignored, per-machine scratch, including history review's coverage and inventory, kept between runs; never startup material |
| `threadwise/` | The install record and the update and uninstall procedures, read only by `threadwise-update` and `threadwise-uninstall` |

When an existing project document already owns an area, the index routes to it instead of a duplicate memory file. Keep detailed rationale and mechanics in their owning code or documents. Distinguish implemented behavior, approved plans, historical claims, and unapproved proposals; do not fill gaps from assumptions.

## Writing and authority

- Completion alone never updates memory, working context, notes, or a delivery diary. Do not append progress history. Refresh working context only when a person directs it. Do not invent a roadmap.
- Offer a short capture review only after an observed expensive correction, abandoned approach, misleading success signal, or hidden-constraint investigation that applicable guidance and nearby code would not explain. Otherwise stay quiet. Follow [capture](capture.md). Permission to assess or continue is not approval of unidentified findings.
- Write only specifically approved findings to `pending/`. Notes and index entries change during [reconciliation](reconciliation.md), after proposed findings and retirements are presented and approved. Pending findings are not guidance.
- Prefer repairing canonical documentation or a discovery route, or separately proposing an automated guard, over a redundant note. Reference and rule edits need task authorization. Curation does not by itself change application code, tests, or policy.
- Approval follows [project rules](projectRules.md). Threadwise adds no reviewer or pull-request requirement and removes none: committed memory changes follow the project's existing review practice. Re-read affected files and preserve unrelated changes.
- Memory commands grant no version-control mutations, production access, writes outside this repository, or unrelated-history mining. Read-only Git inspection is allowed when Git exists. Reading outside the repository is limited to the history sources a person confirms during history review, and to the Threadwise release source that `threadwise/update.md` names during an update.

## Command routing

| Request | Shared action |
|---|---|
| `note-learning` | Assess stated or current work through [capture](capture.md). Confirm each specific finding before writing. |
| `review-history` | Human-invoked [history review](history-review.md) of this machine's past sessions, after the person confirms sources. Confirm each specific finding before writing. |
| `reconcile-memory` | Human-invoked [reconciliation](reconciliation.md) of pending findings and notes. Declare sources. Report coverage honestly. |
| `threadwise-update` | Human-invoked update to a newer Threadwise release through `threadwise/update.md`, within the bounds stated there. |
| `threadwise-uninstall` | Human-invoked removal of Threadwise through `threadwise/uninstall.md`. |
| Other memory-maintenance requests | Selective review under reconciliation. Load every memory file, write progress entries, or rotate history only when a person asks explicitly or project rules direct it. |

Agent adapters only route to these procedures. They do not define second copies.

## Versions and dates

- Threadwise protocol and adapter files carry a `Threadwise template` line or marker naming the upstream template, version, and upstream update date. It is their only version counter. Change it only when applying an upstream update.
- The index, working context, and project references created from templates carry `Version` and `Updated` fields. Increment a version for substantive content changes, not metadata-only review. Use actual edit dates. Existing project documents routed from the index keep their own conventions.
- Only curated notes have `Status` and `Last reviewed` metadata. An edit date is not a source-review date.
- Working context carries branch and date attribution when its focus changes. If Git is absent or has no commits, say so rather than inventing identifiers.

## Historical scope

History review and reconciliation are human-invoked. Neither runs at startup or completion. Conversation histories are read only through [history review](history-review.md), after the person confirms each source and interval; no other memory command implies it. Report gaps instead of claiming complete coverage. Do not export transcripts or modify external histories.

