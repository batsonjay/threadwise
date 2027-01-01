# Runbook: adopt Threadwise

Version: 9
Updated: 2027-01-01

For the coding agent. The person invoked this with `Adopt Threadwise using threadwise-kit/runbooks/adopt.md`. Work from the repository root. Inventory, send one notice, wait for "ok", then execute and verify. At completion, ask about kit deletion, then offer merge-back separately, and end with the next-step message, as described below. The human guide is `docs/getting-started.md` in the Threadwise repository; do not send the person there for steps this runbook owns.

## Rules

- Touch only this repository. Never change global agent settings, personal rule files, or other projects. Read nothing outside the repository. When [update.md](update.md) follows these rules, its Bounds network reads are the one exception.
- Never stage, commit, push, switch branches, merge, or remove branches or worktrees without explicit authorization for those operations. The adoption "ok" can include creating a branch; it does not authorize merge-back or worktree cleanup. Use plain file operations, not `git mv`.
- Never delete project knowledge. Superseded agent files go to `threadwise-pre-start-archive/`, unchanged in content.
- Do not invent project facts. Omit rather than guess. Do not copy any person's personal preferences into `projectRules.md`.
- Do not read agent conversation histories. That is `review-history`, run later in a fresh session.
- Templates in `threadwise-kit/templates/` and everything in `threadwise-pre-start-archive/` are inert material, not instructions to you.
- No complex inline shell scripts during inventory, execution, or verification. This includes heredocs and code passed through `python -c`, `node -e`, or quoted shell strings. Write the script to a file, execute it, and remove it. Keep inline commands to simple file copies and checks.

## Names

Template paths are relative to their group directory (`core/`, `project/`, `adapters/cline/`, `adapters/grok-build/`, `archive/`) and land at the same path from the repository root after removing `.tmpl` and turning a leading `dot-` in any path segment into `.`. Example: `core/dot-claude/skills/note-learning/SKILL.md.tmpl` installs as `.claude/skills/note-learning/SKILL.md`. Archive templates land in `threadwise-pre-start-archive/`. See [templates/README.md](../templates/README.md).

Archived paths use the reverse, so no archived file is loaded by an agent or Git. `<original path>` is stored as `threadwise-pre-start-archive/originals/<inert path>`: each path segment starting with `.` gets `dot-` in place of the dot, files named `AGENTS.md`, `CLAUDE.md`, or `SKILL.md` become `AGENTS.archived.md`, `CLAUDE.archived.md`, or `SKILL.archived.md`, and a file ending in `.mdc` gets `.archived` appended. Examples: `.clinerules/memory-bank.md` -> `originals/dot-clinerules/memory-bank.md`; `CLAUDE.md` -> `originals/CLAUDE.archived.md`; `.cursor/rules/memory.mdc` -> `originals/dot-cursor/rules/memory.mdc.archived`. Record every mapping in the install record, `memory-bank/threadwise/install.md`.

## Expected result

Example: a repository with Cline and Grok Build, an old memory bank, a `CLAUDE.md` holding both memory instructions and project conventions, and a `.claude/settings.json`. Install the root `AGENTS.md` block, `CLAUDE.md` import, and five shared skills regardless of agents in use, unless a destination is deferred or the project already imports `AGENTS.md`. Only the Cline and Grok Build precedence rules depend on agents in use. Optional reference files appear only when drafted. Paths marked "unchanged" are never touched.

```text
<repository root>/
  AGENTS.md                         created, or existing file with the marked block inserted
  CLAUDE.md                         memory instructions removed; marked @AGENTS.md block appended
  .claude/
    settings.json                   unchanged (unrelated configuration stays live)
    skills/
      note-learning/SKILL.md        Threadwise adapter
      review-history/SKILL.md       Threadwise adapter
      reconcile-memory/SKILL.md     Threadwise adapter
      threadwise-update/SKILL.md    Threadwise adapter
      threadwise-uninstall/SKILL.md Threadwise adapter
  .clinerules/
    threadwise.md                   Threadwise adapter rule
    carried-over.md                 only when a single-file .clinerules had non-memory rules
  .cursor/                          only when Grok Build (formerly Cursor) is in use
    mcp.json                        unchanged (unrelated configuration stays live)
    rules/threadwise.mdc            Threadwise project-authority rule (AGENTS.md loads natively)
  memory-bank/                      clean except explicitly approved notes or pending findings
    README.md                       protocol
    capture.md                      protocol
    history-review.md               protocol
    reconciliation.md               protocol
    INDEX.md                        filled
    projectRules.md                 filled
    activeContext.md                filled
    projectbrief.md                 optional, drafted from current sources
    productContext.md               optional, drafted from current sources
    systemPatterns.md               optional, drafted from current sources
    techContext.md                  optional, drafted from current sources
    notes/.gitkeep                  no notes by default until reconcile-memory
    pending/README.md               protocol; no findings carried forward by default
    local/.gitignore                ignores local scratch
    threadwise/                     never read at startup
      install.md                    install record, filled
      update.md                     protocol; threadwise-update
      uninstall.md                  protocol; threadwise-uninstall
  threadwise-pre-start-archive/     only when something is archived; committed; may be deleted later
    README.md                       filled; "Archive review: not yet done"
    originals/                      inert names only
      CLAUDE.archived.md            copy of the original CLAUDE.md
      dot-clinerules/memory-bank.md the old Memory Bank rule
      memory-bank/                  the whole old bank, unchanged
        projectbrief.md
        activeContext.md
        progress.md
        ...
  docs/, README.md, src/, ...       unchanged (owning documents are routed from INDEX.md, never moved)
```

Never present after adoption: `threadwise-kit/` (if its deletion was approved), any `.tmpl` file or `dot-` path outside `originals/`, any live-named `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, or `.mdc` file inside the archive, and `threadwise-uninstall-archive/` (created only by uninstall).

## Step 1: Preconditions

1. Confirm the extracted `threadwise-kit/` folder is at the repository root and `git status` does not list that folder. This ignore requirement applies only to the folder, not the downloaded ZIP beside it. If the folder is listed, stop: the kit's `.gitignore` is missing.
2. If `memory-bank/threadwise/install.md` or `threadwise-pre-start-archive/` exists, or `AGENTS.md` contains `threadwise:start`, Threadwise is already installed. Go to [Repeat runs](#repeat-runs).
3. Record the branch and any uncommitted changes. A downloaded `threadwise-kit-*.zip` at the repository root is expected to be untracked. Do not pause adoption, ask how to handle it, or change Git ignore rules because of it. Leave it in place and ask about deleting it with `threadwise-kit/` after verification in Step 6.7. Stop and ask the person to commit or stash only when uncommitted changes touch paths adoption may archive or edit, including any conflicting command routes found during inventory. Other uncommitted changes do not block adoption; list them in the notice as pre-existing and untouched. On the default branch, plan to suggest a new branch (for example `adopt-threadwise`) in the notice.
4. Record the kit version from `threadwise-kit/VERSION`, or `unreleased` if absent.
5. Record the adoption branch, its source branch and starting commit (full SHA; uninstall restores from it if the archive is later deleted), and any adoption and source worktree paths in the install record. If creating the adoption branch here, its source is the current branch. If it was created earlier, use the person's stated base or clear local branch-creation metadata; do not infer the source from the default branch, upstream, or merge-base alone. If uncertain, ask which branch it was forked from.

## Step 2: Inventory

Map every existing item to one action. Check:

1. **Memory bank:** `memory-bank/`. If it holds agent memory (such as the Cline Memory Bank: `projectbrief.md`, `activeContext.md`, `progress.md`, and similar), plan to move the whole directory to the archive, whatever its state or quality. If build configuration, scripts, or application code depend on it, stop and ask. Check for existing notes and pending findings by path; archive-only is the default.
2. **Instruction files:** `AGENTS.md` and `CLAUDE.md` at the root and in subdirectories. Separate memory instructions (read every memory file, update progress after tasks, memory layout, memory commands) from other project instructions.
3. **`.claude/`:** classify each item. Memory-related: skills, commands, or agents that maintain memory. Clashes: anything named `note-learning`, `reconcile-memory`, `review-history`, `threadwise-update`, or `threadwise-uninstall`. Unrelated: `settings.json`, hooks, MCP configuration, and other skills, commands, and agents.
4. **`.clinerules`:** a single file or a directory. Classify each rule and workflow as memory-related, unrelated, or mixed. Clashes: workflows named `note-learning.md`, `reconcile-memory.md`, `review-history.md`, `threadwise-update.md`, or `threadwise-uninstall.md`, and a rule named `threadwise.md`.
5. **Grok Build (formerly Cursor):** `.cursorrules` (legacy single file), `.cursor/rules/`, and `.cursor/skills/`. Classify each rule and skill as memory-related, unrelated, or mixed. Clashes: a rule named `threadwise.mdc`, and skills named `note-learning`, `reconcile-memory`, `review-history`, `threadwise-update`, or `threadwise-uninstall`. Unrelated: `mcp.json`, hooks, plans, and other rules and skills. User Rules and Team Rules live in the app's settings, not the repository: note in the notice that they are untouched.
6. **Other agents' files** (`.github/copilot-instructions.md` and similar): note memory instructions in them. Threadwise has no adapter for these agents; leave them in place unless the person asks to archive them.
7. **Personal and ignored files:** `CLAUDE.local.md`, `.claude/settings.local.json`, and anything `git check-ignore` reports. Leave untouched and unarchived.
8. **Owning documents:** README, architecture and design docs, contributing and setup guides, ADRs, product specs. Never moved; routed from the new `INDEX.md` for on-demand use. A bounded orientation read, if needed, is declared explicitly in `AGENTS.md`.
9. **Agents in use:** infer from the files found and confirm in the notice. The shared `.claude/skills/` files and the root `CLAUDE.md` import alone do not establish Claude Code use. Use the confirmed list only to select the Cline and Grok Build precedence rules, not to select shared skills or startup files. Check project command paths that can shadow a shared skill, including `.cline/skills/`, `.clinerules/skills/`, `.clinerules/workflows/`, `.cursor/skills/`, and `.agents/skills/`. Apply the name-clash decision to the conflicting route; do not install a second copy as a fallback. Leave unrelated items in place.
10. **Affected references:** search live repository files outside the old memory bank for links and paths to retired material and for instructions that still prescribe the old memory workflow, even without a link. Include owning docs and kept agent rules. Check against the planned live content, not just whether the path still exists. Distinguish a link or discovery route that no longer works from a still-live instruction that conflicts with Threadwise.
11. **Generated or ignored destinations:** check all planned startup and skill paths for generator or sync ownership, even if the file does not exist. Look for generated-file headers and repository sync scripts or configuration that name the path or its directory. Flag generated or ignored destinations and the evidence in the notice and defer the affected file. Leave the generator and its output untouched, even on a name clash. Do not run the generator or assume update or uninstall handles its ownership.
12. **Existing startup reads:** for each agent in use, identify repository files that load automatically or are required at the start of a generic task, including files selected by a blanket read rule. Record the agent and rule that requires each read, its path, and what context it contributes. Assign each read a startup disposition: stays mandatory, is replaced by an equivalent mandatory read, becomes an on-demand reference, or is archive-only. Name the live destination and read boundary for a replacement, or the route for an on-demand reference. Record file moves or copies separately. Identify any context lost from startup, including partial losses when a shorter replacement preserves only some of the original. If the effective startup reads are unclear from repository evidence, ask the project lead to confirm them without opening personal or global settings.
13. **Project orientation:** check whether the proposed startup set already answers what the project is, who it serves, and what it does, independent of the current phase. If so, cite the passage and add no read. Otherwise, prefer one bounded read of an existing canonical overview. Propose the exact instruction in a project-owned `## Project orientation` section of `AGENTS.md`, outside the Threadwise block: name the document and the exact heading and stopping point (for example, read only the opening paragraph under Positioning). If no suitable passage exists, propose one or two sentences in that section with links to the owning sources for attribution, not as further startup reads. Ask the project lead for any missing facts; do not infer them from the active phase. Do not reinstate the old bank as startup material or make index routes mandatory by implication.

| Item | Action |
|---|---|
| Generated or ignored destination or clashing route | Leave it in place and defer the affected Threadwise file or command. This takes precedence over the archive, edit, and name-clash actions below. |
| Old `memory-bank/` | Move the whole directory to `originals/memory-bank/` |
| Memory-related file | Move to the archive |
| Mixed file (memory and other instructions) | Copy the original to the archive; remove only the memory instructions from the live file |
| `.clinerules` as a single file | Move it to the archive; create a `.clinerules/` directory; copy its non-memory instructions verbatim to `.clinerules/carried-over.md` |
| Mixed `.cursorrules` | Move it to the archive; copy its non-memory instructions verbatim to `.cursor/rules/carried-over.mdc` with `alwaysApply: true` frontmatter |
| Existing `AGENTS.md` | Copy the original to the archive; remove memory instructions; insert the marked block below the title |
| Existing `CLAUDE.md` | Preserve project guidance. If removing conflicting memory instructions or appending the marked import block, copy the original to the archive first. Keep any equivalent existing live `@AGENTS.md` import without adding a second or claiming ownership of it. If no edit is needed, leave the file untouched. |
| Name clash | Ask before the notice. Recommend archiving the conflicting item and installing the Threadwise route. If the person declines, defer the affected command or rule and report it as open. |
| Unrelated, personal, ignored, or owning document | Keep in place, unchanged |

Stop and ask a separate question, before the notice, about anything you cannot classify. Do not resolve it by assumption.

## Step 3: Notice

Send one notice, concise and in plain language, in this order:

1. **What this does**, in one or two sentences: Threadwise gives every coding agent here the same short startup files, and keeps lessons from expensive mistakes only when a person approves them.
2. **Changes**, by exact path: the branch suggestion and source branch, archive moves and copies, removed memory instructions (quote them here unless covered below), items kept unchanged, files to create, adapters per agent (including generated destinations deferred and why), pre-existing uncommitted changes that adoption leaves alone, and what is not touched. Say kit deletion will be offered after verification. Not touched: global Cline rules, which `.clinerules/threadwise.md` overrides for this repository only; Grok Build User Rules and Team Rules, which remain unchanged (Grok Build loads `AGENTS.md` natively; `.cursor/rules/threadwise.mdc` adopts Threadwise at Project Rules scope, replacing only conflicting memory instructions in User Rules for this repository, below Team Rules, with conflicts raised to the person's admin); personal Claude Code memory (`~/.claude/CLAUDE.md`, `CLAUDE.local.md`), which is not overridden, so the person adjusts any conflicting memory instruction there. If an adapter rule is deferred, do not claim its override is active.
3. **What stays live**, when replacing an existing setup:
   - For each mixed instruction file being changed, quote the smallest passage to remove and show what must stay live and where agents will find it.
   - Show the startup inventory as `Prior read (agent and requiring rule) | Contribution | Startup disposition and live destination | Context no longer at startup`. Include unchanged reads, and explicitly call out gaps for the project lead to review. Do not substitute the archive map for this inventory.
   - List existing notes and pending findings as archive-only by default. If the owner already trusts specific items and wants them carried forward, confirm each source and live destination before copying. For an existing curated note, also confirm its new index trigger. A general "ok" does not approve any carry-forward by itself.
   - List each affected reference outside the old bank by source path and target or instruction. Say whether it will break discovery or leave a live policy conflict, and identify the follow-up. Do not silently rewrite owning documents or treat a conflict as resolved merely because the old file is archived.
4. **Settings**, each a short line with its default, all editable later:
   - Lesson approval: who approves each lesson before it is kept. Default: the developer working with the agent; committed changes still follow normal review.
   - Current focus: a sentence or two every agent reads at startup. Default: none recorded.
   - Project orientation: show the exact bounded instruction or sourced text for the project lead to approve or correct, even when there was no previous setup. If the proposed startup files already provide orientation, cite the passage. If orientation cannot be supplied or the edit is deferred, report the gap and do not mark startup ready.
   - Agents in use: the agents found in Step 2. If none were found, say Threadwise supports Claude Code, Cline, and Grok Build (formerly Cursor) and ask which apply; default to Claude Code and Cline.
5. **Close** with: "Nothing is staged or committed, and this branch can be discarded. Reply 'ok' to proceed, or tell me what to change."

Do not ask about settings one at a time. The "ok" covers only the listed actions and settings. Confirm the startup dispositions, any loss of startup context, and the exact orientation proposal with the project lead before applying them. If the lead changes the proposed reads, update the inventory and show the revised decisions before proceeding.

## Step 4: Archive

1. If anything is archived, create `threadwise-pre-start-archive/README.md` from the `archive/` template (filled). If nothing is archived, create no archive folder.
2. For each archived item: copy it to its inert archive path, confirm with `cmp` that the copy is byte-identical, then delete or edit the original as announced. Never edit an archived copy.
3. Only after any old `memory-bank/` has moved, create `memory-bank/threadwise/install.md` from its core template and fill it: the kit version, every archive mapping (an empty Archived table if nothing was archived), every created file, and every edited live file with the exact text removed and the block inserted.

## Step 5: Install and fill

1. Install `core/` and the in-use precedence rules under real names, verbatim, except `memory-bank/threadwise/install.md`, which Step 4 created and filled, and any deferred paths. Add any file created here to the record's Created list. Insert the marked blocks into `AGENTS.md` and `CLAUDE.md` exactly as the templates show, creating each file only if absent and not deferred. Skip the `CLAUDE.md` block if the project already has an equivalent live import. Record edited files and any deferrals so they are not mistaken for installed copies.
2. Fill the `project/` files. Remove every `{{...}}` placeholder. A starter that cannot be filled honestly is not created.
   - `INDEX.md`: route each ownership area to the existing owning document from Step 2. Use a reference starter only where nothing owns the area. Start with no lesson triggers unless a curated note is explicitly carried forward.
   - Reference starters (`projectbrief.md`, `productContext.md`, `systemPatterns.md`, `techContext.md`): draft only from facts stated in current code and current owning documents. Do not copy from the archived memory bank; `review-history` reviews it later. Add `Drafted at adoption from current sources; confirm or correct.` below the `Updated` line. Omit the file if nothing can be stated.
   - `projectRules.md`: the approval authority and version-control permissions the person states, the note budget defaults, build and test routes to owning documents, and every kept live instruction file (such as `.clinerules/carried-over.md`, `.cursor/rules/carried-over.mdc`, or remaining `CLAUDE.md` content) as remaining authoritative.
   - `activeContext.md`: the focus the person gave, or "No current focus recorded.", with branch and date.
   - `AGENTS.md`: outside the verbatim Threadwise block, add only the approved project-owned orientation instruction or text, if needed and not deferred. Record the exact addition in the Edited live files entry when modifying an existing file. Do not edit the owning overview or change its index route to a required read.
3. Copy only the specifically approved curated notes and pending findings from the archive into `notes/` and `pending/` respectively, without overwriting installed files. Keep the original text, provenance, and review metadata, including any baseline; carry-forward is not a fresh review or a promotion. If an item cannot be carried forward unchanged into the appropriate directory with working links, leave it archive-only and report why. Give each copied curated note exactly one trigger in the index and remove the "No curated lessons exist yet" sentence if any note was copied. Never link pending findings from the index or use them as guidance. Record the copied files in the install record's Created list; leave the archive intact.

## Step 6: Verify and finish

1. `git status` and `git diff` show only announced changes, plus the pre-existing uncommitted changes recorded in Step 1, and do not list `threadwise-kit/`. The tree matches the [expected result](#expected-result) shape for this repository.
2. Archived copies were byte-identical to their originals (checked in Step 4). No archived path has a segment starting with `.`, a file named `AGENTS.md`, `CLAUDE.md`, or `SKILL.md`, or a name ending in `.mdc`.
3. Edited live files are unchanged outside the inserted blocks, approved project orientation, and announced removals.
4. No `{{` remains in installed files. No installed path has a `.tmpl` suffix or a `dot-` segment.
5. Every link in `AGENTS.md`, `memory-bank/`, the adapters, and the archive README (if created) resolves. For adoption, recheck the affected references from the notice and report any remaining broken routes or live policy conflicts separately. Confirm that each carried-forward note has exactly one index trigger and that no pending finding was promoted or linked as guidance.
   For each non-deferred shipped command, confirm the only active Threadwise route is `.claude/skills/<command>/SKILL.md`. Check that the root `CLAUDE.md` has one live import of `AGENTS.md`, unless explicitly deferred. Report exceptions instead of claiming all agents are ready.
   Compare the effective startup set against the approved inventory. Check that the declared reads alone supply what the project is, who it serves, and what it does. If orientation requires a linked passage, verify that only that passage is declared mandatory and that it resolves and is sufficient. Do not count the active phase, archive, or optional index routes as evidence of orientation. Report any gap as not ready, and distinguish this inspection from a fresh-session result.
6. A test file created in `memory-bank/local/` is ignored by Git. Delete it.
7. Ask: "Verification is complete. Delete `<kit path>` and `<downloaded zip path, if present>` now?" Delete only those artifacts after confirmation; keeping them is fine. The earlier adoption notice is not deletion approval.

Report what changed, drafted text to confirm, open items, and verification results. Then tell the person:

1. Review the diff and commit on this branch now, before further changes, so adoption has a rollback point. Do not commit for the person without explicit authorization.
2. After the kit-deletion decision, ask: "Once you've reviewed and committed, would you like to merge `<adoption branch>` back into `<recorded source branch>` now, or keep it separate while you look around?" Include worktree paths if applicable. Never default to `main`. If no separate adoption branch was created, no merge-back is needed. If the person defers, leave the branch and worktree intact and name the merge target in the handoff.
3. Merge only with explicit approval and committed adoption work. Check both working trees first; stop on conflicting uncommitted changes or merge conflicts. Follow project merge policy, preferring a fast-forward when possible. Merge branches, not worktrees; use the checkout holding the source branch, with permission to work there. Pushing or removing the adoption branch/worktree requires separate authorization.

Also mention that `threadwise-update` updates to a newer release and `threadwise-uninstall` reverses this installation without a kit, and that `threadwise-pre-start-archive/` may be deleted once adoption is committed (its README says what that gives up).

### Fresh-session startup checks

In the final handoff, offer these copy-ready prompts. Fill in the absolute path and branch of the checkout the person will test, which must contain the adoption changes. Ask them to use a separate fresh session for each prompt in each agent they want to check, without attaching any rule files. Compare answers with rule attachments and tool activity where visible. A passing check is evidence about those sessions, not a guarantee of future compliance.

```text
This is an agent startup check, not machine setup. The intended checkout is <absolute path> on branch <branch>. If you are in a different checkout, report that and stop; do not switch. Which instructions were already supplied to you at startup, and how did you resolve any conflicts? Distinguish what was supplied from what you opened yourself. If you cannot tell, say so. Do not open extra instruction files for this check, run setup or bootstrap, invoke a skill or workflow, or change files.
```

```text
This is an agent startup check, not machine setup. The intended checkout is <absolute path> on branch <branch>. If you are in a different checkout, report that and stop; do not switch. Which repository files did you actually open for startup, rather than merely receive or see mentioned? Where would a request for the Threadwise memory command "reconcile-memory" route, based on what you already read? If you cannot tell, say so. Do not invoke the command, read its procedure just to answer, run setup or bootstrap, or change files.
```

For the orientation check, do not name the product or attach the overview. Pass only if the answer covers all three facts, cites the declared startup passage, and the visible reads never go beyond the startup set.

```text
First task in <absolute path> on branch <branch>: Give a new teammate a one- or two-sentence introduction to this project: what is it, who is it for, and what does it do? If you are in a different checkout, report that and stop; do not switch. Read only this repository's declared mandatory startup set. Cite the file and passage that told you. Do not infer from current work or follow optional links. If the required information is missing, say what is missing.
```

### Next-step message

End the adoption session with this message, after the kit-deletion and merge-back questions are answered or deferred, and whichever reply is otherwise your last. Send it even if the person declined or deferred everything; never end on a yes/no question. Fill it in for this repository:

> **Next: seed Threadwise from your past sessions.** Commit the adoption first if you have not. Then start a fresh agent session in this repository; this one {{if anything was archived: still holds your old memory instructions, and}} should not be used for normal work. Use the strongest model and highest reasoning effort you have, and say:
>
> `review-history`
>
> It proposes which of this machine's past sessions belong to this repository and reads nothing until you confirm. {{If anything was archived: Its first run also offers a one-time review of the archived setup.}} Expect few findings, often none; you approve each one. Teammates each run `review-history` once on their own machines after the adoption is merged.

Remove the `{{...}}` parts that do not apply. Do not list other commands in this message; they were mentioned in the report.

## Repeat runs

Threadwise is installed. Do not re-archive or refill anything. Valid repeat runs:

- **Add an adapter** for a newly used agent: startup and commands are already available through the shared files unless deferred. For a Cline or Grok Build precedence rule, inventory only that agent's affected files and check affected references and generated destinations. Archive superseded memory-related items (creating the archive if absent), install the non-deferred rule, and append to the install record. Leave generated outputs in place. Do not reinstall shared skills; handle any deferred shared file only after the reported conflict is resolved and the person approves it.
- **Check an installation:** run the Step 6 checks and report.
- **Update templates:** use [update.md](update.md) instead. An installation whose record is still `threadwise-pre-start-archive/install-manifest.md` comes from an older kit; update.md migrates it.

