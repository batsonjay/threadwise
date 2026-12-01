# Shared agent memory contract

Version: 3
Updated: 2026-12-01

Memory helps Cline and Claude Code avoid expensive repeated mistakes. It is not a delivery diary, a second specification, or an automatic task ledger. Most work produces no note. The human controls priorities and shared findings. Repository-owned guidance is shared authority. Claude personal memory is local scratch, not repository policy.

## Reading

At a new task read [AGENTS.md](../AGENTS.md), this contract, [INDEX.md](INDEX.md), and [activeContext.md](activeContext.md). These are startup reads, not permission to follow every link or to read every memory file. Read [project rules](projectRules.md) before implementation, tests, documentation edits, or state-changing commands. Consult other references only when relevant. Do not bulk-load notes, pending findings, local scratch, or procedures.

Check index note triggers against the intended change and observed symptoms before choosing an approach. Read matching notes and check applicability against current sources. Recheck when scope changes or an initial approach fails. If nothing matches, open no notes. Continuations recover missing relevant context without repeating startup.

## Document ownership

| Document | Owns |
|---|---|
| [Project brief](projectbrief.md) | WHAT: purpose, audiences, capabilities, and boundaries |
| [Product context](productContext.md) | WHY: needs, journeys, constraints, and tradeoffs |
| [System patterns](systemPatterns.md) | Architecture, state ownership, and invariants |
| [Technology context](techContext.md) | Tooling, setup, configuration, and verification constraints |
| [Project rules](projectRules.md) | Instructions and preferences agents must follow |
| [Index](INDEX.md) | Selective reference routes and one recognizable trigger per curated note |
| [Working context](activeContext.md) | Short human-directed current orientation, not history or inferred priorities |
| [Capture](capture.md), [reconciliation](reconciliation.md) | On-demand assessment, confirmed capture, curation, and lifecycle |
| `notes/`, `pending/` | Curated lessons; specifically approved findings awaiting curation. Pending findings are not guidance |
| `local/` | Ignored scratch and bounded review inventories, never startup material |

Substantive references contain the approved product direction and current repository facts. Keep detailed rationale and the implementation sequence in their owning document, with routes rather than duplicate prose. Distinguish implemented behavior, approved plans, historical claims, and unapproved proposals; do not fill gaps from assumptions.

## Writing and authority

- Completion alone never updates memory, working context, notes, or a delivery diary. Do not append progress history. Refresh working context only when the human requests or directs it. Do not invent a roadmap.
- Offer a short capture review only after an observed expensive correction, abandoned approach, misleading success signal, or hidden-constraint investigation that applicable guidance and nearby code would not explain. Otherwise stay quiet. Follow [capture](capture.md). Permission to assess or continue is not approval of unidentified findings.
- Write only specifically approved findings to `pending/`. Notes and index entries change during human-invoked reconciliation, after proposed findings and retirements are presented. Pending findings are not guidance.
- Prefer repairing canonical documentation or a discovery route, or separately proposing an automated guard, over a redundant note. Reference and rule edits need task authorization. Curation does not by itself change application code, tests, or policy.
- Human review is the change boundary. No teammate reviewers, pull-request process, or memory service is required. Re-read affected files and preserve unrelated changes.
- Memory commands grant no Git mutations, production access, writes outside this repository, or unrelated-history mining. Read-only Git inspection is allowed when Git exists. Do not mine private history without an explicit scoped request.

## Command routing

Shared procedures live here, in capture, and in reconciliation. Tool skills and workflows only route to them. These routes replace global defaults that require full-bank loading, automatic progress entries, two-step completion handoffs, or history rotation.

| Request | Shared action |
|---|---|
| `note-learning` | Assess stated or current work through [capture](capture.md). Confirm each specific finding before writing. |
| `reconcile memory bank`, `reconcile-memory` | Human-invoked [reconciliation](reconciliation.md). Declare sources. Report coverage honestly. |
| `update memory bank`, `dry memory update` | Selective review under reconciliation, not a full-bank load, progress entry, or two-step handoff. An explicit request to review every memory file permits that scoped review. A dry update also drafts a commit message in chat when Git can show the change, without committing or creating a message file. |
| `rebalance memory bank`, `rebalance context and progress` | Clarify scope if needed. Curate relevant working context and references. Do not create a progress diary. |
| `rebalance older history` | Require an explicit archival scope before opening any history. Do not rotate automatically. This initialization establishes no archive. |

## Document versions and dates

Maintain independent `Version` and `Updated` fields on the guide, this contract, the index, substantive references, working context, shared procedures, and curated notes. This initialization is Version 1. Do not increment for drafting iterations. After adoption, increment a document for substantive content changes, not metadata-only review. Use actual edit dates.

Only notes have `Status` and `Last reviewed` metadata. An edit date is not a source-review date. Working context has separate branch and date attribution when its focus changes. If Git is absent or has no commits, say so rather than inventing identifiers. Pending entries use capture's branch, date, and source format. Agent adapters and workflows carry `Version` and `Updated` fields too, except `CLAUDE.md`, which stays a bare import. Scratch needs no version counter.

## Historical scope

Reconciliation is human-invoked. It does not run at startup or completion. No history review is authorized or required by this initialization.

Future retrospective work must establish and explicitly scope its sources. Do not assume stores, paths, or formats from another machine or project. Attribute records before content review. Deduplicate continuations. Keep conversation coverage separate from Git coverage when both are in scope. Record attribution confidence, missing sources, review level, and resumable positions in ignored `local/`. Report gaps instead of claiming complete coverage. Do not export transcripts or modify external histories.

