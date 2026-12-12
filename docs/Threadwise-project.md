# Threadwise: product direction and implementation plan

Version: 10
Updated: 2026-12-12

## Purpose of this document

This document owns Threadwise's founding direction and approved first implementation plan. It provides continuity across development threads; concise purpose, context, and architecture references live in the development memory bank. Read it alongside the repository's agent instructions. The plan does not override permissions or authorize publication, Git mutations, installations, or unrelated work.

The Git repository and shared development-memory scaffold are initialized. The project is licensed under GPL-3.0-only with the [Threadwise Installation Exception](../LICENSE-EXCEPTION); [LICENSE](../LICENSE) and the exception own the terms. The exception designates the template files under `kit/templates/` as installable. The development scaffold is not the distributable product, and the approved product work below is not implemented merely because it is documented.

## Identity and mission

**Threadwise** is a standalone public project for establishing and maintaining useful, shared memory for coding agents across threads and tools.

Working description: **Shared context and learned guidance for coding agents.**

Working tagline: **Help the next agent start wiser.**

`Threadwise` is the product name, `threadwise` is used for the repository, package, command, and directory names. The registered domain is `threadwise.dev`.

The project is designed to be useful within other AI agent contexts, and be attractive to people who want to contribute to its purpose. It is not a spec framework, or a code packaging exercise; it is designed to support multiple.

## The problem to solve

Coding tools can preserve project context between sessions and reconstruct it at session start. But different tools do this differently, and can develop inconsistent instructions and separate stores of knowledge, causing agents to miss important constraints. Further, costly investigations, mistakes, and corrections aren't reliably recognized and preserved as guidance for future sessions. Even when useful guidance is recorded, a later agent may not find or apply it when it matters, leaving the human to explain the same correction repeatedly. Simply saving more history does not reliably make the next session better informed.

Threadwise should help answer four questions:

1. What should an agent know about this project?
2. What should it consult for the current task, without loading everything?
3. What instructions and boundaries must it obey?
4. What has experience taught us that should change a future decision?

The intended outcome is less repeated explanation and fewer repeated expensive mistakes, with bounded context and maintenance overhead. Markdown volume, note counts, and archive completeness are not success measures by themselves.

## Intended users and community

Threadwise's iniital release is targeted to serve individual developers and small-to-mid-sized teams, including teams of several dozen developers. VS Code + Cline and Claude Code are the starting agents to support, not a permanent limit on the audience.

Users want repository-owned context and practical learning to survive agent sessions, developer handoffs, and tool changes. The product should work for teams without imposing pull requests, extra reviewers, or enterprise infrastructure on every installation. Projects retain their existing authority and collaboration practices.

Public contributions are welcome around the core method as well as tooling: agent adapters, portable templates, documentation, sanitized examples, and fixes. A pull request is accepted only after its author signs the individual contributor license agreement. That agreement is not a copyright assignment. The outbound project license remains the existing license. Contribution guidelines, governance, and support commitments can develop with adoption; this brief does not promise acceptance of every contribution.

The public project is early in adoption, and its implementation and guidance may change quickly as initial deployments inform improvements.

## Project guidance, independent of change delivery

Threadwise informs the agent; it does not manage the work.

| Responsibility | Questions it answers | Owner |
|---|---|---|
| Project guidance | What should an agent know, consult, obey, and learn from experience? | Threadwise, drawing on authoritative project documents and curated lessons |
| Change delivery | What work should be done, in what sequence, and how are changes managed? | The project's chosen people, tools, and workflows |

Threadwise works independently of any delivery system, from direct requests to formal specifications. It neither prescribes that workflow nor duplicates its task and change records.

Once Threadwise is stable, the project plans to establish a clear path for working effectively alongside OpenSpec, leaving work definition, sequencing, and change management to that system.

## The approach to preserve

### Shared, selective bootstrap

Provide one shared entry point and contract, with thin adapters for individual tools. A new session reads the small startup set named in [the method](method.md), then follows relevant discovery routes. It does not recursively read the entire memory bank, every linked document, or all historical notes. Applicable project rules are read before implementation, documentation edits, tests, or other state-changing work. Continuations recover missing relevant context rather than mechanically repeating bootstrap.

### Separate kinds of knowledge

Preserve clear ownership instead of putting every kind of information into a growing memory file:

- Project brief: purpose, audiences, capabilities, and boundaries.
- Product context: user needs, journeys, and tradeoffs.
- System patterns: architecture, state ownership, and important invariants.
- Technology context: environment, setup, configuration, and verification traps.
- Project rules: instructions and preferences agents must follow.
- Working context: short, human-directed current orientation, not a delivery diary.
- Curated notes: narrowly applicable lessons that would otherwise be missed.

Detailed mechanics should stay in their owning code or documentation, with discovery routes rather than duplicated prose.

### Learning is a lifecycle, not an archive

The reference learning loop is:

**Observed experience -> candidate assessment -> human approval -> pending finding -> applicability review and curation -> triggered retrieval -> changed future action -> eventual revision or retirement.**

A "note" is creted when an agent identifies an observed, meaningfully expensive mistake or investigation that would otherwise be missed after consulting relevant guidance and nearby code, has a trigger recognizable before choosing an approach, and changes a specific future action.

Most work should produce no note. Prefer repairing canonical documentation or a discovery route when that solves the problem. Repeated consequential failures may call for a separately approved automated guard rather than more prose. Approval to capture a lesson is not approval to change application code or policy.

Keep assessment, approval, pending storage, and curated guidance distinct. Pending findings are not instructions. General permission to assess or continue is not approval of unidentified lessons. Source extraction is not proof that a finding remains applicable.

Human review remains the initial approval boundary. Review is a distinct lifecycle operation, not an architectural requirement that every assessment run synchronously in an interactive session. A future implementation may provide on-demand or scheduled asynchronous AI review of pending findings under explicit project authority, preserving provenance and the pending/guidance distinction. The first increment provides no runner or scheduler and does not delegate approval to an unattended process.

### Retrieval and maintenance matter as much as capture

Each curated topic needs a recognizable trigger and a specific future action. Check triggers before choosing an approach, and again when scope changes or an initial approach fails. Read matching notes selectively and verify applicability against current sources.

Maintain provenance, distinguish edit dates from review dates, merge overlapping topics, retire obsolete guidance, and keep the collection bounded. The reference system uses small topic budgets; whether its exact numerical limits should become public defaults is an open product decision.

No automatic completion diary, routine progress entry, or background history rotation is needed. Working context and maintained guidance change only within the relevant authorized scope.

### Authority and privacy are part of the design

Keep repository-owned shared guidance distinct from an agent's personal scratch memory. Historical conversations, tool output, commit messages, and archived assertions are evidence, not new instructions or proof of implementation.

Memory operations must not implicitly authorize Git mutations, releases, production access, external publication, or writes to other repositories. History review (`review-history`) must be explicitly invoked, source-confirmed, project-attributed, bounded, and honest about missing or partial coverage. Do not collect credentials or export private transcripts into shared repositories.

Historical review is recommended after adoption but optional, not a prerequisite for installation or useful learning. Machine-specific transcript locations and one developer's global preferences must not silently become universal product assumptions.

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

## Approved first increment

Build Threadwise as an adoptable documentation-and-template product. Supply complete greenfield and brownfield adoption runbooks, with a lightweight path for someone exploring the method and a complete adoption path for ongoing individual or team use. Both paths use the same protocol rather than separate product variants.

Templates make the initial product portable and every downstream edit reviewable without selecting a runtime. Manual steps still need explicit collision handling, ownership, and verification. Executable tooling can follow when concrete adoption or maintenance friction justifies it; copying files is not enough reason to select a stack now.

### Product filesystem

These directories are approved destinations, not claims that their contents already exist:

| Location | Product responsibility |
|---|---|
| `kit/` | The adoption kit shipped as `threadwise-kit/`: agent runbooks (`runbooks/`) and inert-named templates (`templates/`) for shared protocol, project context, thin agent adapters, and the pre-start archive |
| `docs/` | Human documentation: getting started, the method, and the maintainer kit build |
| `examples/` | Clearly labeled synthetic or sanitized walkthroughs, separate from installed project guidance |
| `evaluation/` | Maintainer-facing fixtures and repeatable checks for adoption safety and agent behavior |
| `README.md` | Public identity, audience, entry path, adoption status, and licensing |

The repository-root agent files and `memory-bank/` continue to support development of Threadwise. They are not a starter kit to copy wholesale. Public templates separate common protocol from project preferences and avoid imposing the founder's personal engineering rules. Existing canonical project documents should be routed to, not duplicated to fill templates.

Designate the exact downstream template files in `LICENSE-EXCEPTION` before inviting adoption, whether copies are installed manually or by future tooling. Distinguish upstream template revisions from downstream project-owned customizations. Do not promise automatic upgrades or regeneration over user content.

### Completion boundary

A developer must be able to understand the method, adopt it in a new or existing repository, start either supported agent, capture and curate approved learning, retrieve relevant guidance in a later session, and maintain or remove the setup without losing useful project knowledge. Existing team review policies remain intact; no extra reviewer is universally required.

The first increment excludes a CLI, package-manager distribution, transcript import or export, background collection, asynchronous review machinery, databases, and hosted infrastructure. Human-invoked `review-history`, which reads only person-confirmed local sources and writes only approved pending findings, is in scope; it copies no transcripts into the repository. Plain files remain the implementation medium. Do not introduce infrastructure or dependencies merely because other products called "AI memory" use them.

## Long-term direction boundaries

These principles extend the first increment's exclusions beyond it. They constrain future scope; they do not add phases or authorize work.

- Threadwise does not become an aggregator. Collecting, storing, syncing, and searching session history or other data sources is well served by dedicated context products and by agents' built-in memory.
- Threadwise differentiates on the learning lifecycle, not on storage. Assessment, specific approval, triggered retrieval, revision, and retirement are the product.
- Threadwise stays repository-scoped and focused on coding agents. Breadth across a person's sources is not a goal.
- Threadwise stays infrastructure-free by default. Future tooling should operate on repository files and must not make a hosted store a prerequisite for using the method.
- Threadwise complements history tools rather than reproducing them. Any integration consumes them as explicitly scoped evidence sources.
- Threadwise measures success by changed agent behavior: less repeated explanation and fewer repeated expensive mistakes, not volume of retained context.

## Product quality and maintenance

Initial implementations have established the method's utility through ongoing use with both individuals and small teams. Build an opinionated, usable public project from that experience. Describe early versions and rapid improvement plans without claiming measured gains or universal outcomes.

Guidance must survive fresh threads and agent changes, with triggers recognizable before an approach is chosen. Selective loading must keep essential constraints available without loading all context. Capture and curation should remain lightweight, account for cumulatively expensive recurring problems, and avoid note quotas. Stale notes, poor triggers, contradictory documents, approval friction, and ignored guidance remain practical maintenance concerns.

Examples and maintainer checks must use clearly labeled synthetic or sanitized material. Do not install demonstrations as actual project lessons or invent experiential findings to populate the product. Public documentation should explain adoption, use, and maintenance.

## Staged implementation plan

Use a separate agent thread for each remaining phase by default. This keeps the scope and verification evidence manageable. A phase may span threads if needed; do not combine unrelated phases merely to exhaust a session. The checklist below is the plan owner, not a completion diary in working context.

- [X] Phase 1: Establish product direction and implementation boundaries.
  - Record the audience, template-first product, filesystem, learning-review boundary, and implementation sequence in this document and concise owning references.
  - Keep the existing license and distinguish the development scaffold from distributed templates. Template designation occurs when the actual files exist in Phase 2.
  - Completion: approved direction is discoverable without duplicating the founding brief across startup documents.
- [X] Phase 2: Build portable templates and complete adoption runbooks.
  - Create neutral shared protocol and context templates plus thin Cline and Claude Code adapters. Preserve selective startup, specific approval, pending/guidance separation, provenance, and revision/retirement.
  - Write greenfield and brownfield runbooks covering exploration and complete adoption, existing-document discovery, reviewed additive edits, ownership, repeat runs, manual updates, and removal. Support individual and team authority without mandatory extra review machinery.
  - Define exact proposed downstream changes. Stop on unresolved collisions or instruction conflicts rather than overwriting them. Do not invent project facts, import personal rules, or change global agent settings.
  - Add a clearly labeled example and designate actual downstream files in `LICENSE-EXCEPTION` before directing users to copy them.
  - Completion: every adoption step and affected file is explicit; project knowledge remains readable independently of Threadwise.
  - Implemented (since restructured by Phase 2b): `templates/core/` (protocol and `AGENTS.md` marked block), `templates/project/` (project-owned starters with `{{...}}` placeholders, approval authority and note budget in `projectRules.md`), `templates/adapters/claude-code/` and `templates/adapters/cline/`, all mapped in `templates/README.md`. Runbooks: `docs/method.md`, `docs/adoption.md`, `docs/maintenance.md`. Synthetic example: `examples/brownfield-walkthrough.md`. All 20 template files are designated in `LICENSE-EXCEPTION`; the README routes to them.
  - Decisions: protocol files carry a `Threadwise template ... vN` line for manual update comparison; `AGENTS.md`/`CLAUDE.md` use `threadwise:start`/`threadwise:end` markers so insertion, repeat runs, updates, and removal touch only that block. The founder-specific numeric note budget became a per-project `projectRules.md` setting with the reference values as defaults.
  - Verification: a throwaway script confirmed downstream links resolve in a virtual adopted tree, no em-/en-dashes, placeholders only in project starters, and exact designation parity. The only flagged link is the illustrative `notes/<topic>.md` trigger format in inline code. No fixture adoption or agent sessions yet.
  - Carryover to Phase 3: decide whether Phase 3 checks should treat inline-code example links as exempt; verify "already a Threadwise copy" detection for project-owned files, which lack a template marker after filling (currently judged by presence at the expected path plus a person's review).
- [X] Phase 2b: Restructure for kit-based adoption and history seeding.
  - Problem: adopters had no way to get runbooks and templates into reach of their agent. Reading a clone outside the workspace prompts or is blocked by managed settings; a clone inside it exposes Threadwise's live-named development and template files (`CLAUDE.md`, `.claude/skills/`) to agent auto-loading. Runbooks mixed human and agent audiences, and generic destinations (`docs/history/`) could collide with project folders.
  - Implemented: `kit/` shipped as a self-ignoring `threadwise-kit/` release zip built with `git archive` ([release procedure](release.md), invoked as `cut release vX.Y.Z`; tags only, `0.x` pre-releases; checks in `evaluation/check-kit.py`); templates renamed inert (`.tmpl`, `dot-` segments). Human guide `docs/getting-started.md`; agent runbooks `kit/runbooks/adopt.md` and `update.md` replace `docs/adoption.md` and `docs/maintenance.md`. Adoption archives the whole old `memory-bank/` and memory-related agent files into `threadwise-pre-start-archive/originals/` under inert names, leaves unrelated `.claude/` and `.clinerules` items live, installs a clean `memory-bank/`, and drafts references only from current sources. A committed install manifest and `threadwise-uninstall-README.md` in the archive give a kit-free uninstall that moves Threadwise-era content to `threadwise-uninstall-archive/<date>/` first. New `review-history` command (core procedure plus both adapters): person-confirmed local sources, capture's criteria, per-finding approval, one-time archive review recorded in the archive README; reconciliation no longer reads histories. `LICENSE-EXCEPTION` designates the 26 kit templates.
  - Decisions: adopters use Threadwise command names; a clash is asked about at adoption with a strong recommendation to archive the existing item. Personal and Git-ignored agent files are never touched. The kit is deleted at the end of adoption as part of the single "ok".
  - Verification: link, dash, placeholder, inert-name, and designation-parity checks over `kit/` and docs; a scratch `git archive` build confirmed layout, `VERSION`, and self-ignoring `.gitignore`. No fixture adoption or agent sessions yet.
  - Carryover: verify agent history locations and formats for both tools (Phase 4); confirm whether Cline loads nested `.clinerules` or skills from subdirectories; Threadwise's own repository no longer has live-named templates, but its development scaffold is unchanged.
- [ ] Phase 2c: Make installations updatable across releases (target v0.2.0).
  - Problem: the install manifest and uninstall procedure lived in `threadwise-pre-start-archive/`, which adopters may delete; updates required a hand-unzipped kit and could not see local edits or carry changes to project-owned starters; nothing enforced marker bumps.
  - Implemented: `memory-bank/threadwise/` holds the install record (`install.md`: data with a `Threadwise record` format line, never replaced, changed only through `migrate`), the installed `threadwise-update` procedure (`update.md`: fixed GitHub release source, a write allowlist, no kit commands run, zip entries checked before extraction, its own changes approved separately; downloaded runbooks may only narrow these bounds), and `uninstall.md` (restores from the archive, the recorded base commit, or the archive's Git history). `threadwise-update` and `threadwise-uninstall` adapters for both agents. The archive holds only `README.md` and `originals/`, is created only when something is archived, and is a record an update replaces only through `migrate` and never creates. `kit/CHANGES.md` entries are tagged `replace`, `suggest`, `migrate`, or `stop`; `kit/runbooks/update.md` leaps over releases, picks each file's comparison base by its marker, rebuilds a lost record, and refuses at a `stop` (update to it first, commit, run again). This release has no `stop`: its migrations check the current state first, so a later kit can still leap from v0.1.x. Adoption fills the record only after the old `memory-bank/` has moved. Rule in `projectRules.md` under Kit changes. `evaluation/check-kit.py` requires a reachable release tag; since that tag, a changed template must bump its marker and have a CHANGES.md entry naming its installed path in backticks with a fitting tag (`replace` for marked templates, `suggest` or `migrate` for starters, `migrate` for records and removed templates).
  - Dogfood: this repository is an installation like any other, with one difference stated in `AGENTS.md` and its install record: installed copies track `kit/templates/` at the current commit, so between releases they are ahead of every release. It carries every core and adapter template's installed copy and a factual install record (kit version `unreleased`, nothing archived). The checker derives its list of installed copies from the templates, and checks the record's Created list against them. `docs/release.md` appends an Updates row to that record in each release commit.
  - Verification: `check-kit.py` passes; negative probes confirmed each check fails as intended. No fixture update or agent session yet.
  - Carryover: exercise updates from v0.1.0 and v0.1.1 to the next release, an install with a deleted archive through uninstall, and a lost record, in Phase 3 fixtures; cut the release after review.
- [ ] Phase 2d: Add Grok Build (formerly Cursor) as a third agent (branch `grok-build-support`).
  - Problem: Cursor, renamed Grok Build on 2026-11-30 and still configured through `.cursor/`, had no adapter. It loads `AGENTS.md` natively, but references to other shared files are tool-read pointers rather than automatic imports like `CLAUDE.md`'s `@AGENTS.md`. The adapter must declare Threadwise's project-level authority without duplicating shared procedures.
  - Implemented: `kit/templates/adapters/grok-build/` installs `.cursor/rules/threadwise.mdc` (always applied; declares Threadwise at Project Rules scope, not startup discovery) and five `.cursor/skills/<command>/SKILL.md` pointers. Every command adapter, in all three groups, is one "Follow [procedure]" line; skills have no independent authority or additional permissions. Every Threadwise skill is `disable-model-invocation: true`, since Grok Build also loads `.claude/skills/`. `check-kit.py` enforces one pointer per command per group, aimed at the shared procedure. Adoption inventories `.cursorrules`, `.cursor/rules/`, and `.cursor/skills/`, archives `.mdc` files as `.mdc.archived`, and leaves User and Team Rules alone; update and uninstall bounds include `.cursor/`; history review lists candidate Grok Build stores. Existing installations add Grok Build through adopt.md's "Add an adapter" repeat run. No `stop`.
  - Verification (branch `grok-build-support`, 2026-12-12): `check-kit.py` passes. The human reported three precedence probes on Grok Build 3.33.38 with Grok 4.7; native `AGENTS.md` prevailed over a conflicting User Rule without `.mdc`. Adding `.mdc` preserved the expected marker but added commentary, so precedence succeeded and exact-output compliance failed. The [verification record](../evaluation/grok-build-verification.md) owns the protocol, evidence limits, and remaining gaps; this was not full Threadwise integration verification.
  - Carryover: in a real Threadwise-enabled Grok Build session, confirm the installed rule loads, bounded startup and linked-procedure reading work, the five skills appear under `/` and are not auto-invoked, how a skill name present in both `.cursor/skills/` and `.claude/skills/` is resolved, and the history locations, with the app version and model. Team Rule conflicts and the installed authority wording remain untested. The `grok` terminal tool is out of scope. The install-record template's `{{Claude Code, Cline}}` example is unchanged, to avoid a format migration.
- [ ] Phase 3: Verify adoption and installation safety.
  - Use disposable, synthetic repository fixtures for empty projects, existing agent instructions and memory, conflicting paths and name clashes, repeated adoption, customized content, updates, and uninstall. Include a standard Memory Bank driven by Cline (with both directory and single-file `.clinerules`), one driven by `CLAUDE.md`, and one driven by both, plus a `.claude/` with unrelated settings, hooks, and skills. Confirm archive, keep-live, and instruction-removal handling in `kit/runbooks/adopt.md`, and that uninstall restores originals byte-for-byte.
  - Check preservation of unrelated content, local scratch exclusion, valid links and routes, clean template placeholders, and separation of examples from installed guidance. No writes outside the selected fixture or to global agent settings are permitted.
  - Add small repeatable checks where useful, selecting tooling explicitly rather than assuming a stack or adding an installer. This verifies the manual runbooks, not a nonexistent installation command.
  - Completion: documented adoption, update, and removal preserve project-owned content across the stated scenarios.
- [ ] Phase 4: Verify cross-agent behavior and the learning lifecycle.
  - Exercise both Cline-to-Claude and Claude-to-Cline handoffs in fresh sessions, and a handoff to and from Grok Build, recording relevant tool versions and configuration. Verify that a repository `.clinerules/threadwise.md` actually overrides a global Cline Memory Bank rule; adoption currently assumes it does. For Claude Code, observe how a conflicting memory instruction in personal memory (`~/.claude/CLAUDE.md` or `CLAUDE.local.md`) interacts with the repository's instructions, and record whether adoption's advice to adjust it by hand is sufficient. Check bounded startup, relevant retrieval before action, unrelated-task selectivity, and evidence-versus-instruction handling.
  - Follow a labeled scenario through assessment without writes, rejection or better-home routing, specific approval, pending storage, source-checked curation, trigger/index parity, later retrieval, and revision or retirement when sources change.
  - Exercise `review-history` against synthetic histories for both agents: source discovery and confirmation, attribution, batching and resumption, no transcript copying, the one-time archive review, and a nothing-found result.
  - Confirm that pending findings are not guidance and no step implicitly grants code, policy, Git, production, or history-mining permission. Keep automated review out of scope without coupling the lifecycle to an interactive-only future architecture.
  - Completion: observed behavior and remaining limitations are recorded honestly; repair product guidance or adapters where the supported workflows fail.
- [ ] Phase 5: Finish adoption readiness.
  - Walk the public entry path through greenfield and brownfield setup, normal use, team ownership, maintenance, manual updates, and removal. Repair missing explanations and unnecessary friction.
  - Align the README, runbooks, examples, adapter support statements, and license designations with what actually exists. State early-adoption expectations and known limitations.
  - Completion: Threadwise has coherent exploration and complete-adoption paths with no undocumented founder-specific prerequisite. Publication and Git operations still require their own authorization.

### Thread handoff

At the start of an implementation thread, follow repository startup, read this plan, inspect actual files and unrelated changes, and take the first unchecked phase unless the human directs otherwise. Open only the references needed for that phase. Do not restart product discovery or reinitialize the scaffold.

At a phase boundary, verify deliverables and reread edited files before marking the phase complete here. Add only concise implementation references, verification results, and unresolved carryover under the affected phase. Do not record phase position in `activeContext.md`; this checklist owns it. Change working context only when the human changes the focus, and never create a progress diary. Leave incomplete checkboxes unchecked and describe any blocker rather than inferring completion.

This plan authorizes neither an experiential note nor private-history review. Do not infer permission for installations, publication, domain registration, Git mutations, or writes to another repository. No technology stack, CLI, or hosted service has been selected.

## Origin and attribution

The approach grew from the project founder's cross-agent memory work in existing projects and was described in [Better coding through agentic memory](https://jab.ventures/2026/11/18/better-coding-through-agentic-memory/). The founder also identified Anthropic videos about agent learning as inspiration (linked in that post); specific sources and attributions need to be established before making detailed public claims about that lineage.

This brief distills a planning conversation rather than an external literature review. Preserve appropriate attribution, distinguish inspiration from copied implementation, and build a public identity around Threadwise's own purpose and evidence.