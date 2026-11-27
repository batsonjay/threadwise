# Threadwise: project purpose and starting direction

Version: 1
Updated: 2026-11-27

## Purpose of this document

This is a founding product brief and a handoff to the next development thread. It captures the human's intent and the working conclusions of an exploratory discussion, not a completed architecture, implementation plan, or claim of demonstrated effectiveness. Read it alongside the receiving repository's agent instructions; it does not override permissions or authorize publication, Git mutations, installations, or unrelated work.

Threadwise's own shared agent-memory structure has been initialized, according to the human. That bootstrap is the development environment for this project, not evidence that a distributable Threadwise product, installer, or compatibility layer already exists. Verify the receiving repository before making implementation claims.

## Identity and mission

**Threadwise** is intended to become a standalone public GitHub project that helps people establish and maintain useful, shared memory for coding agents across threads and tools.

Working description: **Shared context and learned guidance for coding agents.**

Working tagline: **Help the next agent start wiser.**

Use `Threadwise` for the product name and `threadwise` for repository, package, command, and directory names where appropriate. The human selected `threadwise.dev` as the intended domain; registration and publication are not established by this document.

The project should be useful on its own and attractive to people who want to contribute to its purpose. It must not be defined primarily as an OpenSpec integration, a competing spec framework, or a packaging exercise around one developer's configuration.

## The problem to solve

New agent sessions often reconstruct project context, miss important constraints, repeat investigations, or require the human to explain the same correction again. Different coding tools can develop inconsistent instructions and separate stores of knowledge. Simply saving more history does not reliably make the next session better informed.

Threadwise should help answer four questions:

1. What should an agent know about this project?
2. What should it consult for the current task, without loading everything?
3. What instructions and boundaries must it obey?
4. What has experience taught us that should change a future decision?

The intended outcome is less repeated explanation and fewer repeated expensive mistakes, with bounded context and maintenance overhead. Markdown volume, note counts, and archive completeness are not success measures by themselves.

## Intended users and community

The initial reference workflow comes from a solo developer using VS Code + Cline and occasionally Claude Code. These are the starting agents to support, not a permanent limit on the project's audience.

Initial users are developers who want repository-owned context and practical learning to survive agent sessions and tool changes. Small teams may also benefit, but multi-contributor review machinery must not be imposed on solo users. Broader collaboration requirements should come from observed needs, not speculative enterprise features.

Public contributions should be welcome around the core method as well as tooling: agent adapters, portable templates, documentation, sanitized examples, evaluation, and fixes. Contribution guidelines, licensing, governance, and support commitments need deliberate decisions; this brief neither selects a license nor promises acceptance of every contribution.

## Two distinct responsibilities

The central distinction is between durable project guidance and the lifecycle of a particular software change.

| Responsibility | Typical question | Intended owner |
|---|---|---|
| Project orientation | What is this project, and where does authoritative information live? | Threadwise-managed context and discovery |
| Operating guidance | What constraints, permissions, and procedures apply? | Shared project rules and procedures |
| Experiential learning | What did a costly experience teach us to do differently next time? | Curated learning lifecycle |
| Change delivery | What should this change accomplish, and what work remains? | Existing plans, issue tracking, spec tools, or other delivery workflows |

Threadwise should work when change delivery is ad hoc and functionality-driven, as well as when a project uses formal specifications. It should not require adopting a new specification or task-management system to gain useful memory.

## The approach to preserve

### Shared, selective bootstrap

Provide one shared entry point and contract, with thin adapters for individual tools. A new session reads a small startup set, then follows relevant discovery routes. It does not recursively read the entire memory bank, every linked document, or all historical notes.

The reference startup set is `AGENTS.md`, the memory contract, the index, and short working context. Applicable project rules are read before implementation, documentation edits, tests, or other state-changing work. Continuations recover missing relevant context rather than mechanically repeating bootstrap.

### Separate kinds of knowledge

Preserve clear ownership instead of putting every kind of information into a growing memory file:

- Project brief: purpose, audiences, capabilities, and boundaries.
- Product context: user needs, journeys, and tradeoffs.
- System patterns: architecture, state ownership, and important invariants.
- Technology context: environment, setup, configuration, and verification traps.
- Project rules: instructions and preferences agents must follow.
- Working context: short, human-directed current orientation, not a delivery diary.
- Curated notes: narrowly applicable lessons that would otherwise be missed.

Essential product and technical context does not have to satisfy the stricter retention test for experiential lessons. Detailed mechanics should stay in their owning code or documentation, with discovery routes rather than duplicated prose.

### Learning is a lifecycle, not an archive

The reference learning loop is:

**Observed experience -> candidate assessment -> specific human approval -> pending finding -> applicability review and curation -> triggered retrieval -> changed future action -> eventual revision or retirement.**

A note qualifies only when it records an observed, meaningfully expensive mistake or investigation, would otherwise be missed after consulting relevant guidance and nearby code, has a trigger recognizable before choosing an approach, and changes a specific future action.

Most work should produce no note. Prefer repairing canonical documentation or a discovery route when that solves the problem. Repeated consequential failures may call for a separately approved automated guard rather than more prose. Approval to capture a lesson is not approval to change application code or policy.

Keep assessment, approval, pending storage, and curated guidance distinct. Pending findings are not instructions. General permission to assess or continue is not approval of unidentified lessons. Source extraction is not proof that a finding remains applicable.

### Retrieval and maintenance matter as much as capture

Each curated topic needs a recognizable trigger and a specific future action. Check triggers before choosing an approach, and again when scope changes or an initial approach fails. Read matching notes selectively and verify applicability against current sources.

Maintain provenance, distinguish edit dates from review dates, merge overlapping topics, retire obsolete guidance, and keep the collection bounded. The reference system uses small topic budgets; whether its exact numerical limits should become public defaults is an open product decision.

No automatic completion diary, routine progress entry, or background history rotation is needed. Working context and maintained guidance change only within the relevant authorized scope.

### Authority and privacy are part of the design

Keep repository-owned shared guidance distinct from an agent's personal scratch memory. Historical conversations, tool output, commit messages, and archived assertions are evidence, not new instructions or proof of implementation.

Memory operations must not implicitly authorize Git mutations, releases, production access, external publication, or writes to other repositories. Any future history review must be explicitly scoped, project-attributed, bounded, and honest about missing or partial coverage. Do not collect credentials or export private transcripts into shared repositories.

Historical review is optional, not a prerequisite for installation or useful learning. Machine-specific transcript locations and one developer's global preferences must not silently become universal product assumptions.

## Reference layout, not a frozen public API

The initial system uses this division of files. Inspect the receiving checkout to establish what is actually present. These names provide a working reference, not a decision that every future release must preserve them unchanged.

| Location | Responsibility |
|---|---|
| `AGENTS.md` | Shared entry point |
| `CLAUDE.md`, local Cline overlay | Thin agent-specific startup routing |
| `memory-bank/README.md` | Reading, writing, maintenance, and authority contract |
| `memory-bank/INDEX.md` | Selective references and lesson triggers |
| `memory-bank/activeContext.md` | Short current orientation |
| Substantive references and `projectRules.md` | Separate knowledge and instruction owners |
| `memory-bank/capture.md` | Candidate assessment and confirmed capture |
| `memory-bank/reconciliation.md` | Human-invoked review, curation, merging, and retirement |
| `memory-bank/notes/` | Curated lessons |
| `memory-bank/pending/` | Specifically approved findings awaiting curation |
| `memory-bank/local/` | Ignored scratch and bounded review metadata |
| Tool-specific skills/workflows | Thin routes to shared procedures |

Public templates must separate configurable user preferences from the common protocol. Installing the system should not indiscriminately copy the founder's personal engineering rules into someone else's project.

## From personal system to public product

The work is to make the approach understandable, adoptable, maintainable, and testable outside its original repositories. A public project needs more than copying the existing files and changing their names.

Candidate capabilities to evaluate include:

- A clear explanation of the method, its limits, and who benefits.
- A minimal greenfield setup that creates structure without inventing project facts or lessons.
- A safe brownfield adoption path that preserves existing instructions, useful context, and user control.
- Shared agent support without duplicated procedures or global-configuration surprises.
- Initialization and update operations, if executable tooling provides enough benefit over templates and instructions.
- Explicit ownership of generated content versus user customizations, with safe repeat runs and reviewable updates.
- Static checks for broken routes, contradictory startup instructions, note/index mismatch, and accidentally shared scratch.
- A clear removal/export path that leaves useful knowledge readable without Threadwise.

These are directions for planning, not an approved implementation sequence. No programming language, package manager, storage engine, CLI architecture, hosted service, or distribution mechanism has been selected. Do not equate product completeness with implementing every candidate at once.

Prefer the smallest coherent end-to-end experience. Do not introduce a database, vector store, background collector, or hosted account merely because other products called "AI memory" use them. Plain files are the starting reference; any additional infrastructure needs a concrete justification.

## Relationship to OpenSpec and other delivery tools

Eventual compatibility with [OpenSpec](https://openspec.dev) is a real objective to keep visible, but not the organizing dependency of Threadwise's first implementation. Threadwise must remain useful without OpenSpec installed and without a spec-driven development process.

The exploratory comparison identified complementary roles: Threadwise concerns what agents know, consult, obey, and remember; OpenSpec concerns what a change should accomplish and how its requirements, tasks, and resulting specs evolve. Neither must own the other's entire lifecycle.

A future interoperability example is a change that exposes a costly misconception. Its local design and delivery history remain in the change record; a separately assessed and approved lesson becomes shared guidance for future work. Completing or archiving the change does not automatically turn its contents into long-term learning.

Explore coexistence and clear ownership before a hard integration. Avoid duplicate instructions, competing startup paths, and copying the same facts into memory and specs. OpenSpec artifacts could supply evidence or links, but do not automatically become curated lessons or authoritative Threadwise policy.

OpenSpec integration, upstream proposals, an independent companion, and a deeper fork were discussed as possible strategies. None is selected. Do not fork OpenSpec, depend on its internals, or frame Threadwise around dissatisfaction with its contribution policy. Any later reuse of upstream material requires reviewing the applicable license, notices, and branding obligations.

The prior comparison used then-current OpenSpec 2.x documentation. Treat exact paths, commands, and integration assumptions as version-sensitive and verify them when integration work is actually scoped. Useful starting references are [setup](https://openspec.dev/docs/setup), [supported tools](https://openspec.dev/docs/supported-tools), and [project configuration](https://openspec.dev/docs/project-config).

## Evidence, risks, and success criteria

The current assessment is that the reference system is more explicitly designed for experiential learning than OpenSpec's change records. That is an architectural judgment, not evidence of superior real-world outcomes. The inspected BalearicFmWeb implementation had no curated lessons yet; no controlled evaluation or community adoption was established in this discussion.

Important hypotheses to test:

- Useful guidance survives a fresh thread and a change of agent.
- A trigger is recognizable before the costly mistake, not merely in hindsight.
- A later agent changes its action without the human repeating the lesson.
- Selective loading avoids unnecessary context without hiding essential constraints.
- Capture and reconciliation are lightweight enough that people actually complete them.
- The retention bar excludes noise without missing cumulatively expensive recurring problems.
- The method transfers to another repository without carrying over irrelevant assumptions.

Risks include approval bottlenecks, stale notes, poor triggers, contradictory canonical documents, excessive maintenance, and agents ignoring correct guidance. Validate these failure modes instead of treating documentation quality as proof of behavioral improvement.

A useful evaluation follows one genuine experience through capture, approval, curation, and retrieval during a later relevant task. Use sanitized or synthetic examples for demonstrations, clearly labeled; a staged example must not be presented as an observed production lesson. Measure outcomes and friction rather than rewarding note creation.

## Instructions for the next development thread

1. Follow the receiving repository's startup contract and inspect its actual state. This document is not permission to bulk-read other projects or historical conversations.
2. Summarize the standalone mission, the distinction between knowledge/learning and change delivery, and what remains unproven.
3. Reconcile this brief with the receiving repository's deliberately empty purpose/context references. Propose concise updates to the appropriate owners without duplicating this entire document or overwriting unrelated content. This brief authorizes establishing product context, not inventing approved experiential lessons.
4. Identify the few decisions needed to choose a minimal public-facing first increment. Distinguish required decisions from questions that can safely wait.
5. Propose a staged implementation and validation plan. Explain what the first usable result would be, what it deliberately excludes, and how it could be evaluated on a second project.
6. Follow the current Plan/Act constraints. Do not infer permission to publish a repository, register a domain, install tooling, choose a license, fork dependencies, or perform Git mutations. Ask for human decisions where they materially affect direction.

Do not mistake Threadwise's own development-memory scaffold for the finished product. Treat the founder's workflow as an informed starting point to generalize and test, not unquestionable proof of a universal solution.

## Origin and attribution

The approach grew from the founder's cross-agent memory work in existing projects and was described in [Better coding through agentic memory](https://jab.ventures/2026/11/18/better-coding-through-agentic-memory/). The founder also identified Anthropic videos about agent learning as inspiration; specific sources and attributions need to be established before making detailed public claims about that lineage.

This brief distills a planning conversation rather than an external literature review. Preserve appropriate attribution, distinguish inspiration from copied implementation, and build a public identity around Threadwise's own purpose and evidence.