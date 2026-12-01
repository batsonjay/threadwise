# Reconcile shared agent memory

Version: 2
Updated: 2026-11-27

Human-invoked curation under [the contract](README.md) and [capture's retention bar](capture.md). No pull request, extra reviewer, unattended mining, or quota is required for this solo project. No history review is authorized or required by initialization.

## How to invoke

Say `reconcile-memory` in chat, use `/reconcile-memory` in Claude Code, or select `reconcile-memory.md` from Cline's workflow menu. All routes use this procedure.

By default, review pending findings and existing Notes against current project guidance and relevant sources. Propose additions, merges, revisions, or retirements, and wait for approval of the specific changes before writing. Preserve unprocessed pending content. If nothing needs changing, report that without creating files. Do not review historical conversations or mine Git history unless the human explicitly authorizes those sources and their scope.

## Procedure

1. Inspect branch and status without changing them. If Git is absent or has no commits, record that instead of inventing identifiers. Preserve unrelated changes. Do not initialize a repository, fetch, pull, switch, stage, or commit without authorization.
2. Declare the pending findings, Notes, and current sources in scope before review. Historical review additionally requires explicit source and interval authorization; a generic memory request does not grant it. Do not assume stores, paths, or formats from another machine or project. Never use historical code diffs as a lesson-mining source unless that source was explicitly scoped.
3. For explicitly authorized historical review only, attribute records before content review. Deduplicate records and group continuations. Include activity that crosses a window boundary. Record uncertain attribution, missing or unreadable sources, and other-machine or deleted-history gaps rather than inventing completeness.
4. For explicitly authorized historical review only, review bounded batches. Keep only resumable metadata, cursors, disposition, and gaps in ignored `local/`. Never export transcripts. Label metadata inventory, triage, selected deep review, and complete review distinctly. Truncated output is not review of omitted material.
5. Distinguish actual human input from injected rules, tool results, assistant assertions, wrappers, and quoted material. Commit messages can corroborate. They do not prove a fix. Old instructions do not override current rules.
6. Test candidate applicability against routed canonical guidance and narrowly relevant current sources. Prefer documentation or discovery repair, an existing topic, or a separately proposed guard over a new note. Record expensive observed residue only.
7. Present kept, rejected, merged, and retired candidates, with better homes and reasons. Obtain human approval of each specific new finding before writing pending files or curated notes. General permission to continue is not approval of unidentified lessons. Confirmed pending content still needs current-source review.
8. For approved topics, write focused notes and one matching trigger in the index. Keep note and index entries in parity. Remove only processed pending content. Preserve unreviewed work. Update working context only when the human directs it. Do not record routine completion as history.
9. Validate links, anchors, parity, source IDs, the note budget, ignored scratch, and duplication. Report coverage separately by source, including unresolved gaps and the actual review level. No code, tests, production checks, or Git writes are implicit.

## Note lifecycle and budget

Aim for at most about 12 focused topics, with a ceiling of 20. Aim for 30-45 lines each, and at most 60, shorter when that is enough. These are ceilings, not targets. Add supporting occurrences to an existing topic before creating a new one. Keep zero notes when none qualify. Retire obsolete findings, duplicate canonical guidance, and unrecognizable triggers. Merge overlapping topics and preserve provenance, including a deleted committed pending entry by commit rather than a dead path. Repeated prose failures suggest a separately approved rule or guard, not more notes.

```markdown
# Focused topic

Version: 1
Updated: YYYY-MM-DD
Status: reviewed
Last reviewed: YYYY-MM-DD | branch <actual branch or none> | baseline <SHA or none>

## Finding
Finding: <non-obvious observed lesson>
When it matters: <recognizable planned change or symptom>
Do differently: <specific action and canonical route>
Source: <task or session ID and date; supporting issue, commit, or document>
```

Extraction alone uses `Status: draft` and `Last reviewed: not yet reviewed`. Review the whole topic against current relevant sources before marking it reviewed. That label means source-checking. It does not mean human approval, passing tests, or deployment. Preserve original evidence separately from review metadata. Follow [version and date rules](README.md#document-versions-and-dates).
