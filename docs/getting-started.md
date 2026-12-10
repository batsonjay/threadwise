# Getting started with Threadwise

Version: 3
Updated: 2026-12-10

A few minutes' read for a person deciding whether to adopt Threadwise in an existing repository, and how. Your coding agent does the detailed work; this page tells you what to say and what to expect. For the ideas behind it, read [the method](method.md).

## Is it for you?

Threadwise is likely to help when one or more of these is true:

- Your team uses more than one coding agent (for example Claude Code and Cline), and each has its own instructions and memory.
- Your agent "memory" is an ever-growing pile, such as a Memory Bank whose progress log nobody prunes, with little guidance on what to read when.
- Agents keep making the same expensive mistakes, and people keep re-explaining the same constraints.

It is probably not worth it for a short-lived repository, or if your agents already start from a small, current set of instructions and rarely repeat mistakes. Threadwise does not track tasks or manage delivery; your existing workflow keeps that.

Today it supports Claude Code, Cline, and Grok Build, the desktop app formerly called Cursor (renamed on 2026-11-30; it still keeps its settings in `.cursor/`). Grok Build support is new and not yet verified in real sessions. Its separate terminal tool, `grok`, is not specifically supported, although it reads `AGENTS.md`. It is early and changing quickly.

## Adopt it

1. **Work on a branch,** for example `git switch -c adopt-threadwise`, optionally in a separate worktree. Note which branch you started from; that is the eventual merge target, not necessarily `main`. Committing other work first keeps the adoption diff easy to review; the agent only insists when your uncommitted changes touch agent or memory files.
2. **Get the kit.** Download `threadwise-kit-vX.Y.Z.zip` for the newest version on the [releases page](https://github.com/batsonjay/threadwise/releases), or run `gh release download vX.Y.Z --repo batsonjay/threadwise -p 'threadwise-kit-*.zip'`. Early versions are pre-releases, so name the version. Unzip it at your repository root, which creates `threadwise-kit/`. The folder ignores itself in Git; after verification the agent asks whether to delete it and the zip. Everything the agent needs is inside your repository, so no access outside it is required.
3. **Start a fresh agent session at the repository root and say:**

   > `Adopt Threadwise using threadwise-kit/runbooks/adopt.md`

4. **Read the agent's notice, then say "ok".** The agent inventories your repository and lists every file it will archive, edit, and create, and stops for a question on anything it does not recognize. After your "ok" it:
   - moves your existing agent memory setup, such as the old `memory-bank/` and memory-related `CLAUDE.md`, `.clinerules`, `.claude/`, and `.cursor/` items, unchanged into `threadwise-pre-start-archive/`. Unrelated configuration, such as hooks, permissions, and other skills and rules, stays live;
   - creates a clean `memory-bank/`, a shared `AGENTS.md` entry point, and thin adapters for the agents you use;
   - drafts short reference files only from facts in your current code and documents, and asks you to confirm them;
   - leaves your global and personal agent settings alone, including Grok Build User Rules and Team Rules, which live in the app rather than the repository.
5. **Review the diff and commit on the branch.** Nothing is ever committed for you. Committing now keeps the next steps in a separate diff and gives you a rollback point.
   The agent also offers to merge adoption back into the branch you started from, naming it explicitly. You can do that now or keep the branch/worktree while you look around. A merge needs your approval; worktree cleanup and pushing are separate decisions.
6. **Start a fresh session.** The adoption session still holds your old memory instructions. Ask the new session what it read at startup; it should name a small set of files, not your whole memory.

Changed your mind? Say `threadwise-uninstall`. It restores your earlier setup and keeps anything learned under Threadwise in `threadwise-uninstall-archive/`. No kit is needed. An installation from an older kit, without `memory-bank/threadwise/`, uses the phrase from that kit instead: `Uninstall Threadwise using threadwise-pre-start-archive/threadwise-uninstall-README.md`.

Once adoption is committed you may delete `threadwise-pre-start-archive/`, for example where top-level folders are policed. Uninstall then restores your old setup from Git history instead. You give up restoring without that history, and the one-time archive review below, so run `review-history` first if you want it. The install record Threadwise needs lives in `memory-bank/threadwise/`.

## Seed it with what your agents already learned

Your past agent sessions hold lessons: corrections, abandoned approaches, and long investigations. In a fresh session, using the most capable model and the highest reasoning effort you have (it is a large analysis job), say:

> `review-history`

The agent proposes which of your local session histories belong to this repository and waits for you to confirm. Its first run also offers a one-time review of the archived pre-Threadwise setup, for lessons and rules worth carrying forward. One person does that review for the whole team.

Expect few findings, often none. Threadwise keeps only lessons that were expensive, that current documentation would not reveal, that have a recognizable trigger, and that change what an agent does. You approve each finding individually. Approved findings go to `memory-bank/pending/`, one file each. They are candidates, not yet guidance. Commit them.

## Bring in your team

Merge the adoption branch through your usual process. Then each teammate pulls, starts a fresh session, runs `review-history` once on their own machine against their own histories, and commits their pending findings. Teammates need nothing installed beyond their agent.

When everyone has contributed, one designated person runs:

> `reconcile-memory`

The agent checks each pending finding against current sources, merges duplicates across people, and proposes notes, documentation fixes, or rejections. You approve each one, and it writes the curated notes and their triggers. Commit as usual.

## Day to day

- After an expensive wrong turn or correction, say `note-learning`. It assesses only the current session.
- When pending findings accumulate or a note looks stale, run `reconcile-memory` again.
- `memory-bank/activeContext.md` holds a short current focus. Update it when your focus changes, not after every task.
- To update to a newer Threadwise, say `threadwise-update` (or `threadwise-update vX.Y.Z`). The agent downloads that release's kit from GitHub into your repository, shows one notice of what changes, and keeps your local edits. You can skip releases. In the rare case that a release cannot be skipped, the agent stops, names it, and asks you to update to it first, commit, and run the update again. Without network access, download and unzip the kit yourself and say `Update Threadwise using threadwise-kit/runbooks/update.md`. An installation without `memory-bank/threadwise/update.md` comes from an older kit and has no `threadwise-update` yet; use the unzip phrase once.

Agents never stage, commit, or push because of a Threadwise command. Your review practice stays as it is; Threadwise adds no reviewer.
