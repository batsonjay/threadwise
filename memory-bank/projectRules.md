# Project rules

Version: 5
Updated: 2026-12-22

Shared rules for every coding agent in this repository. Read before implementation, tests, documentation edits, or state-changing commands. Memory lifecycle is owned by [the contract](README.md).

## Authority

- Approval of findings and curation: the developer working with the agent. Committed memory changes follow normal review. This repository requires no extra reviewer.
- Version-control operations agents may perform without asking: read-only inspection only. The phrase `cut release vX.Y.Z` is the one exception. It authorizes exactly the operations listed in [the release procedure](../docs/release.md) for that version, and it replaces the global release workflow here. This repository has no npm or production branch.
- Other instruction files that remain authoritative: none. `.clinerules/threadwise.md` overrides conflicting global Cline memory defaults for this repository only.

## Note budget

Aim for at most 12 curated topics, with a ceiling of 20, and at most 60 lines per note. These are ceilings, not targets.

## Approach

- KISS, DRY, and surgical changes. Use the minimum that solves the problem. No speculative abstractions, adjacent cleanup, or flexibility nobody asked for.
- Present a plan before implementation. Resolve meaningful ambiguity before acting. Do not pick an unstated interpretation and run. Re-plan if facts invalidate the approach.
- Do not revisit a settled minor choice unless new information contradicts it or the human asks.

## Commands and Git

- Do not infer version-control authorization from a memory request. Do not initialize a repository unless asked. Prefix Git commands likely to paginate with `GIT_PAGER=''`.
- No complex inline shell scripts. This includes heredocs and code passed through `python -c`, `node -e`, or quoted shell strings. Write the script to a file, execute it, and remove it. Keep inline commands to simple file copies and checks.
- Do not start applications unless requested.

## Testing and external boundaries

- Use deterministic, isolated tests and established project tooling once it exists. Do not invent a test command, test framework, or logging convention. Do not run tests or installs merely to validate documentation.
- Build and test command: `python3 evaluation/check-kit.py` from the repository root. There is no application test suite.
- Production access, and any write outside this repository, require explicit approval. Do not resolve production credentials in routine tests or mutate production data.
- Do not put credentials or unnecessary personal information in memory.

## Documentation

Use one physical source line per prose paragraph or list-item paragraph. Preserve tables, code, and Markdown-significant line breaks. Use plain hyphens, not em-dashes or en-dashes.

## Kit changes

Adopted repositories update by leaping from their installed release to the newest, so every change under `kit/templates/` must be updatable that way.

This applies whenever a change touches `kit/`, whether or not the person says so. The phrase `kit change` (for example "proceed as a kit change") invokes it explicitly. It also applies when the person approves a plan whose files turn out to include `kit/`.

1. **Before the first edit,** re-read this section and state a short adoptability plan: each affected installed path and its tag (`replace`, `suggest`, `migrate`, `stop`), the marker bumps, and how an installation at each published release reaches the end state. If the right tag is unclear, or a `stop` seems needed, say so and ask before editing.
2. **While editing,** follow the rules below.
3. **Before reporting done,** run `python3 evaluation/check-kit.py`, re-read the `Unreleased` entries against the final diff, and in the report list the entries added or changed.

- Bump the `Threadwise template` marker of each changed protocol or adapter template, and copy it to this repository's installed counterpart. A new template gets an installed counterpart here and an entry in the Created list of `memory-bank/threadwise/install.md`. Starter templates under `project/` have no marker.
- Records are data, not templates: `memory-bank/threadwise/install.md` carries a `Threadwise record` format line and `threadwise-pre-start-archive/README.md` is filled per repository. Change their format only through `migrate`, never `replace`.
- Add one entry under `## Unreleased` in `kit/CHANGES.md` (create that heading at the top if the last release removed it), tagged `replace` (a marker changed or a template is new: say why), `suggest` (an edit to a project-owned file, for the person to approve), `migrate` (a rename, removal, move, or format change, written as check-then-apply against the end state, safe to repeat and to skip), or `stop` (the change cannot be written against the end state, usually because it changes how updating works: give the reason).
- Prefer `migrate` over `stop`. A `stop` makes every older installation update to that release, commit, and update again.
- A later change that invalidates an earlier `Unreleased` entry updates that entry rather than adding a contradicting one.
- `python3 evaluation/check-kit.py` fails when a template changed since the last release tag without a marker bump or a CHANGES.md entry that names its installed path in backticks with a fitting tag (`replace` for marked templates; `suggest` or `migrate` for starters; `migrate` for records and removed templates). It cannot judge whether a migration's check is correct; reason about each published starting version.

## Memory boundary

- Do not write memory, working context, notes, or a delivery diary automatically. Do not mine private history without an explicit, scoped request. Past conversations are read only by `review-history`, from sources the person confirms.
- Pending findings are not guidance. Permission to assess or continue is not approval of unidentified lessons.
