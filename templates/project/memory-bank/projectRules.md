# Project rules

Version: 1
Updated: {{YYYY-MM-DD}}

Shared rules for every coding agent in this repository. Read before implementation, tests, documentation edits, or state-changing commands. Memory lifecycle is owned by [the contract](README.md). Route to existing instruction files rather than copying them here.

## Authority

- Approval of findings and curation: {{for example "the developer working with the agent", or "any maintainer; committed memory changes follow our normal review"}}.
- Version-control operations agents may perform without asking: {{for example "read-only inspection only"}}.
- Other instruction files that remain authoritative: {{paths, or "none"}}.

## Note budget

Aim for at most {{12}} curated topics, with a ceiling of {{20}}, and at most {{60}} lines per note. These are ceilings, not targets.

## Commands, tests, and boundaries

- Build and test commands: {{commands or route to the owning document; "none established" if none}}.
- Production, credentials, and external systems: {{boundaries}}.
- Never put credentials or unnecessary personal information in memory.

## Project preferences

{{Optional. Only preferences this project has agreed on, not one person's global habits. Delete this section if empty.}}
