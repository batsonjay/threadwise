# Project rules

Version: 2
Updated: 2026-12-08

Shared rules for Cline and Claude Code. Read before implementation, tests, documentation edits, or state-changing commands. Memory lifecycle is owned only by [the contract](README.md).

## Approach

- KISS, DRY, and surgical changes. Use the minimum that solves the problem. No speculative abstractions, adjacent cleanup, or flexibility nobody asked for.
- Present a plan before implementation. Resolve meaningful ambiguity before acting. Do not pick an unstated interpretation and run. Re-plan if facts invalidate the approach.
- Do not revisit a settled minor choice unless new information contradicts it or the human asks.

## Commands and Git

- The human controls Git. Read-only inspection is allowed. Branch changes, staging, commits, merges, pulls, pushes, tags, and destructive actions need explicit authorization. Do not infer authorization from a memory request. Do not initialize a repository unless asked.
- Exception: the phrase `cut release vX.Y.Z` authorizes exactly the Git and GitHub operations listed in [the release procedure](../docs/release.md), for that version only. It replaces the global release workflow here; this repository has no npm or production branch.
- Prefix Git commands likely to paginate with `GIT_PAGER=''`.
- No complex inline scripts or heredocs. Write a file, execute it, and remove temporary artifacts. Do not put quoting-heavy bodies into shell strings.
- Do not start applications unless requested.

## Testing and external boundaries

- Use deterministic, isolated tests and established project tooling once it exists. Do not invent a test command, test framework, or logging convention. Do not run tests or installs merely to validate documentation.
- Production access, and any write outside this repository, require explicit approval. Do not resolve production credentials in routine tests or mutate production data.
- Do not put credentials or unnecessary personal information in memory.

## Documentation

Use one physical source line per prose paragraph or list-item paragraph. Preserve tables, code, and Markdown-significant line breaks. Use plain hyphens, not em-dashes or en-dashes.

## Memory boundary

- Do not write memory, working context, notes, or a delivery diary automatically. Do not mine private history without an explicit, scoped request.
- Pending findings are not guidance. Permission to assess or continue is not approval of unidentified lessons.
