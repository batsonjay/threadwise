# Threadwise: product direction and implementation plan

Version: 14
Updated: 2026-12-22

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

Threadwise's initial release is targeted to serve individual developers and small-to-mid-sized teams, including teams of several dozen developers. VS Code + Cline, Claude Code, and Grok Build (formerly Cursor) are the starting agents to support, not a permanent limit on the audience.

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

Each supported agent reaches the shared entry point differently. Claude Code imports it through root `CLAUDE.md`, included even if Claude Code is not in use. Cline inlines it as Workspace AGENTS.md, and `.clinerules/threadwise.md` overrides conflicting global memory defaults. Grok Build loads `AGENTS.md` natively; `.cursor/rules/threadwise.mdc` declares Threadwise's project-level authority rather than enabling startup discovery. All three agents use the same thin routes under `.claude/skills/`.

| Location | Responsibility |
|---|---|
| `AGENTS.md` | Shared entry point |
| `CLAUDE.md`, `.clinerules/threadwise.md`, `.cursor/rules/threadwise.mdc` | Thin agent-specific routing |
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

A developer must be able to understand the method, adopt it in a new or existing repository, start any supported agent, capture and curate approved learning, retrieve relevant guidance in a later session, and maintain or remove the setup without losing useful project knowledge. Existing team review policies remain intact; no extra reviewer is universally required.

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

Each line of work has its own checkbox. A phase heading is context, not a checkbox. Check a line only when its proof or testing is complete, and leave a line unchecked rather than inferring it from neighboring work.

### Phase 1: Establish product direction and implementation boundaries

- [X] Record the audience, template-first product, filesystem, learning-review boundary, and implementation sequence in this document and concise owning references.
- [X] Keep the existing license and distinguish the development scaffold from distributed templates. Template designation occurs when the actual files exist.
- [X] Approved direction is discoverable without duplicating the founding brief across startup documents.
### Phase 2: Build portable templates and complete adoption runbooks

- [X] Create neutral shared protocol and context templates plus thin Cline and Claude Code adapters. Preserve selective startup, specific approval, pending/guidance separation, provenance, and revision/retirement.
- [X] Write greenfield and brownfield runbooks covering exploration and complete adoption, existing-document discovery, reviewed additive edits, ownership, repeat runs, manual updates, and removal. Support individual and team authority without mandatory extra review machinery.
- [X] Define exact proposed downstream changes. Stop on unresolved collisions or instruction conflicts rather than overwriting them. Do not invent project facts, import personal rules, or change global agent settings.
- [X] Add a clearly labeled example and designate actual downstream files in `LICENSE-EXCEPTION` before directing users to copy them.
- [X] Every adoption step and affected file is explicit; project knowledge remains readable independently of Threadwise.
- [X] Protocol files carry a `Threadwise template ... vN` line, and `AGENTS.md` and `CLAUDE.md` use `threadwise:start` and `threadwise:end` markers. The note budget is a per-project `projectRules.md` setting.
- [X] `check-kit.py` strips inline code before checking links, so the illustrative `notes/<topic>.md` trigger is exempt.
- [X] Repeat runs detect an installation by `memory-bank/threadwise/install.md`, `threadwise-pre-start-archive/`, or a `threadwise:start` marker, and do not refill project-owned files.
### Phase 2b: Restructure for kit-based adoption and history seeding

Adopters had no way to get runbooks and templates into reach of their agent. A clone outside the workspace prompts or is blocked; a clone inside it exposes live-named template files to auto-loading. Runbooks mixed human and agent audiences, and generic destinations could collide with project folders.

- [X] Ship `kit/` as a self-ignoring `threadwise-kit/` release zip, with inert template names (`.tmpl`, `dot-` segments). The [release procedure](release.md) is `cut release vX.Y.Z`.
- [X] Replace the mixed runbooks with `docs/getting-started.md`, `kit/runbooks/adopt.md`, and `kit/runbooks/update.md`.
- [X] Adoption archives the old memory setup under inert names, leaves unrelated agent files live, installs a clean `memory-bank/`, and drafts references only from current sources.
- [X] Add `review-history`: person-confirmed local sources, capture's criteria, per-finding approval, and a one-time archive review. Reconciliation does not read histories.
- [X] Designate the kit templates in `LICENSE-EXCEPTION`.
- [X] A name clash is asked about, with a strong recommendation to archive the existing item. Personal and Git-ignored agent files are never touched.
- [X] Link, dash, placeholder, inert-name, and designation-parity checks pass, and a scratch `git archive` build confirmed layout, `VERSION`, and the self-ignoring `.gitignore`.
- [ ] Confirm whether Cline loads nested `.clinerules` or skills from subdirectories.
### Phase 2c: Make installations updatable across releases

The install record and uninstall procedure originally lived in an archive adopters may delete. Updates required a hand-unzipped kit, could not see local edits, and nothing enforced marker bumps.

- [X] Move the install record, `threadwise-update`, and `threadwise-uninstall` to `memory-bank/threadwise/`. The record is data, never replaced, and changes only through `migrate`.
- [X] Bound the installed update: fixed GitHub release source, write allowlist, no kit commands run, zip entries checked before extraction, and its own changes approved separately.
- [X] Uninstall restores from the archive, the recorded base commit, or the archive's Git history.
- [X] `kit/CHANGES.md` uses `replace`, `suggest`, `migrate`, and `stop`. The update leaps releases, rebuilds a lost record, and refuses at a `stop`.
- [X] `check-kit.py` requires a marker bump and a fitting CHANGES.md entry for every template changed since the last release tag. Negative probes confirmed each check fails as intended.
- [X] This repository carries every core and adapter template's installed copy. Its copies track `kit/templates/` at the current commit, so between releases they are ahead of every release.
- [X] Cut the v0.2.0 release.
### Phase 2d: Add Grok Build (formerly Cursor) as a third agent

Cursor was renamed Grok Build on 2026-11-30 and is still configured through `.cursor/`. It loads `AGENTS.md` natively, but references to other shared files are tool-read pointers rather than automatic imports. The `grok` terminal tool is out of scope.

- [X] Install `.cursor/rules/threadwise.mdc`, which declares Threadwise at Project Rules scope rather than enabling startup discovery. v1.0.0 also installed `.cursor/skills/` duplicates; the current kit consolidates commands under `.claude/skills/`.
- [X] Check one shared, intent-gated pointer per shipped command, with `disable-model-invocation: true` for hosts that honor it.
- [X] Adoption inventories `.cursorrules`, `.cursor/rules/`, and `.cursor/skills/`, archives `.mdc` files as `.mdc.archived`, and leaves User and Team Rules alone. Update and uninstall bounds include `.cursor/`.
- [X] Precedence probes on Grok Build 3.33.38 with Grok 4.7: native `AGENTS.md` prevailed over a conflicting User Rule without `.mdc`. Adding `.mdc` preserved the expected marker but added commentary, so exact-output compliance failed. The [verification record](../evaluation/grok-build-verification.md) owns the evidence limits.
- [ ] In a real Threadwise-enabled Grok Build session, confirm the installed rule loads, with the app version and model.
- [ ] Confirm bounded startup and linked-procedure reading.
- [ ] Confirm the five skills appear under `/` and are not auto-invoked.
- [ ] Confirm startup and command discovery on a Cline-only adoption opened later in Grok Build with no `.cursor/` adapter, using the shared-only layout.
- [ ] Confirm Grok Build history locations.
- [ ] Test a Team Rule conflict and the installed authority wording.
### Phase 3: Verify adoption and installation safety

This verifies the runbooks, not an installer. `check-kit.py` already covers links, placeholders, inert names, license designation, adapter pointers, and dogfood copies. A real adoption counts only where an install record or an inspected result supports the claim. Do not name private repositories here. No test may write outside its fixture or to global agent settings.

- [X] Greenfield adoption, kit v1.0.0, in a disposable non-Git folder: nothing archived, Claude Code and Cline installed, and reference starters omitted because nothing stated those facts. The kit was still present, and the folder was not kept as durable proof.
- [X] Directory `.clinerules`, kit v0.2.0 on 2026-12-16: unrelated rules stayed live, one memory sentence was removed from a kept rule, and the old bank was archived. The record also notes approved departures, including generated Cline workflows.
- [X] Directory `.clinerules`, v0.1.1 overlay of a pre-release layout on 2026-12-09: the memory rule was archived and unrelated rules stayed. Its record says archive-based uninstall covers only the archived paths.
- [X] Unrelated `.claude/` skills stayed live in the v0.2.0 adoption, and `settings.json` still holds hooks. Its `CLAUDE.md` held only `@AGENTS.md`, so this is not memory driven independently by both tools.
- [X] A generated adapter destination in that same adoption: Cline workflows come from the project's sync command, not the kit templates. The person walked the agent through it and then changed the runbook, so this is the rule's origin, not an independent rerun.
- [X] Name clash, accepted path: existing command files were archived and replaced.
- [X] One recorded update from v0.1.1 to an unreleased kit on 2026-12-09. Commit `4d7b9d6` is the product response to update trouble, not a fixture result.
- [ ] Single-file `.clinerules`, including recreation of the directory and `carried-over.md`.
- [ ] A `CLAUDE.md` that was the whole memory store. A completed adoption is remembered, but the file handling and proof are absent.
- [ ] A pre-adoption `.cursorrules` or `.cursor/` setup: classify, archive, and leave unrelated items live.
- [ ] Decline a name clash and confirm that adapter file is deferred rather than overwritten.
- [ ] Repeat adoption and "add an adapter" without re-archiving or refilling the existing setup.
- [ ] Update an installation that has local edits, and confirm those edits are carried forward or explicitly kept.
- [ ] Uninstall and restore from the archive.
- [ ] Uninstall and restore from the recorded base commit.
- [ ] Uninstall and restore from Git history after the archive was deleted.
- [ ] Update a real v0.1.0 installation to a later release.
- [ ] Rebuild a lost install record through an update.
### Phase 4: Verify cross-agent behavior and the learning lifecycle

Record the tool version and configuration with each session. The Grok Build terminal tool (`grok`) remains out of scope. The Grok Build checks listed under Phase 2d stay there.

- [ ] Hand off a repository from Cline to Claude Code in fresh sessions.
- [ ] Hand off a repository from Claude Code to Cline in fresh sessions.
- [ ] Hand off a repository to and from Grok Build in fresh sessions.
- [ ] Verify that `.clinerules/threadwise.md` overrides a global Cline Memory Bank rule. Adoption currently assumes it does.
- [ ] Observe how a conflicting Claude Code personal-memory instruction interacts with the repository, and record whether adjusting it by hand is sufficient.
- [ ] Check bounded startup, relevant retrieval before action, unrelated-task selectivity, and evidence-versus-instruction handling.
- [ ] Follow a labeled scenario through assessment without writes, rejection or better-home routing, specific approval, and pending storage.
- [ ] Follow that scenario through source-checked curation, trigger and index parity, later retrieval, and revision or retirement when sources change.
- [ ] Exercise `review-history` against a synthetic Cline history: source confirmation, attribution, batching and resumption, no transcript copying, the one-time archive review, and a nothing-found result.
- [ ] Exercise `review-history` against a synthetic Claude Code history, with the same checks.
- [ ] Exercise `review-history` against a synthetic Grok Build history, with the same checks.
- [ ] Confirm that pending findings are not treated as guidance.
- [ ] Confirm that no learning step implicitly grants code, policy, Git, production, or history-mining permission.
- [ ] Record observed limitations honestly, and repair product guidance or adapters where a supported workflow fails.
### Phase 5: Finish adoption readiness

Publication and Git operations still require their own authorization.

- [ ] Walk the public entry path through greenfield setup, and repair missing explanations.
- [ ] Walk the public entry path through brownfield setup, and repair missing explanations.
- [ ] Walk normal use, team ownership, maintenance, manual updates, and removal.
- [ ] Align the README, runbooks, examples, adapter support statements, and license designations with what actually exists.
- [ ] State early-adoption expectations and known limitations.
- [ ] Confirm the exploration and complete-adoption paths have no undocumented founder-specific prerequisite.

### Thread handoff

At the start of an implementation thread, follow repository startup, read this plan, inspect actual files and unrelated changes, and take the first unchecked phase unless the human directs otherwise. Open only the references needed for that phase. Do not restart product discovery or reinitialize the scaffold.

At a phase boundary, verify deliverables and reread edited files before checking the completed lines here. Add a new checkbox for work discovered during the phase; do not bury it in prose. Do not record phase position in `activeContext.md`; this checklist owns it. Change working context only when the human changes the focus, and never create a progress diary. Leave incomplete checkboxes unchecked and describe any blocker rather than inferring completion.

This plan authorizes neither an experiential note nor private-history review. Do not infer permission for installations, publication, domain registration, Git mutations, or writes to another repository. No technology stack, CLI, or hosted service has been selected.

## Origin and attribution

The approach grew from the project founder's cross-agent memory work in existing projects and was described in [Better coding through agentic memory](https://jab.ventures/2026/11/18/better-coding-through-agentic-memory/). The founder also identified Anthropic videos about agent learning as inspiration (linked in that post); specific sources and attributions need to be established before making detailed public claims about that lineage.

This brief distills a planning conversation rather than an external literature review. Preserve appropriate attribution, distinguish inspiration from copied implementation, and build a public identity around Threadwise's own purpose and evidence.