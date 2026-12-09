# Project rules

Version: 3
Updated: 2026-12-09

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
- No complex inline scripts or heredocs. Write a file, execute it, and remove temporary artifacts. Do not put quoting-heavy bodies into shell strings.
- Do not start applications unless requested.

## Testing and external boundaries

- Use deterministic, isolated tests and established project tooling once it exists. Do not invent a test command, test framework, or logging convention. Do not run tests or installs merely to validate documentation.
- Build and test command: `python3 evaluation/check-kit.py` from the repository root. There is no application test suite.
- Production access, and any write outside this repository, require explicit approval. Do not resolve production credentials in routine tests or mutate production data.
- Do not put credentials or unnecessary personal information in memory.

## Documentation

Use one physical source line per prose paragraph or list-item paragraph. Preserve tables, code, and Markdown-significant line breaks. Use plain hyphens, not em-dashes or en-dashes.

## Memory boundary

- Do not write memory, working context, notes, or a delivery diary automatically. Do not mine private history without an explicit, scoped request. Past conversations are read only by `review-history`, from sources the person confirms.
- Pending findings are not guidance. Permission to assess or continue is not approval of unidentified lessons.
