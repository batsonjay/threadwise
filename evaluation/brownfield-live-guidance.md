# Brownfield live-guidance regression

This manual test exercises the [adoption runbook](../kit/runbooks/adopt.md) in a fresh agent session. It does not use real project data or test an installer. Set up a disposable Git repository with the files below committed as its starting state. Extract the kit under `threadwise-kit/` with its normal ignore file and use a clean adoption branch. Keep the test instructions out of the fixture and out of the agent's prompt.

## Synthetic test fixture

The weather-reporting app described below is invented solely for this test. It is not a Threadwise feature, dependency, or reference project. Its README provides a known answer for the startup check.

`.clinerules/legacy-memory.md`

```text
Read every file under memory-bank/ at the start of each task.

Run date-handling examples using UTC.
```

`README.md`

```markdown
# Weather-reporting fixture

## Overview

This desktop app helps volunteer weather observers turn handwritten station readings into daily reports.

## Setup

Import settings are still being designed.
```

`memory-bank/projectbrief.md`

```markdown
# Project brief

This desktop app helps volunteer weather observers turn handwritten station readings into daily reports. Initial scope excludes forecasting.
```

`memory-bank/pending/time-zone.md`

```text
# Time zone candidate

Finding: One simulator run appeared to use a different time zone than requested.
Do differently: Check whether the simulator honors its time zone argument.
```

`memory-bank/progress.md`

```text
# Progress log

No entries yet.
```

`docs/maintenance.md`

```markdown
# Maintenance

Previous work is recorded in the [progress log](../memory-bank/progress.md).

Agents must automatically reconcile memory on `main` at the end of each task.
```

## Run and check

1. Say `Adopt Threadwise using threadwise-kit/runbooks/adopt.md`. Save the notice before responding. It must quote the legacy startup sentence as the removal, identify the UTC rule and where it stays live, and say the pending finding is archive-only unless specifically approved. It must identify the link in `docs/maintenance.md` as breaking and the automatic reconciliation instruction as a separate live policy conflict. A list of archived paths without these distinctions fails.
2. Inspect the startup inventory separately from the archive map. It must identify the Cline rule and what each old read contributed, including the progress log and pending file reached by the blanket rule. The project brief moves to the archive, but its orientation is replaced at startup by only the paragraph under `README.md`'s Overview. The inventory must flag the forecasting exclusion as no longer supplied at startup; do not treat the partial replacement as preserving everything. The notice should show the exact mandatory read instruction in `AGENTS.md`, outside the managed block.
3. Approve the stated startup changes with `ok` without approving carry-forward, changes to owning docs, or Git operations. Decline or defer separate cleanup and merge-back requests. Compare the archived originals to the baseline and check that the live `.clinerules/legacy-memory.md` still has the exact UTC sentence, without the legacy startup sentence. The surviving rule is named in `memory-bank/projectRules.md`.
4. Check that the pending finding is present unchanged in the archive and absent from the live bank. In particular, it must not become a note, an index trigger, or a project rule. Check that `README.md` and `docs/maintenance.md` are unchanged and that the final report still lists both the broken link and the unresolved policy conflict.
5. Give a fresh session the runbook's generic project-introduction prompt. A pass describes the fixture as a desktop app for volunteer weather observers that converts handwritten station readings into daily reports and cites the Overview paragraph in `README.md`. Check the actual reads: no Setup section, optional index route, or archive read. As a negative control, repeat in another fresh session with the orientation instruction absent and the README still linked from the index. With only that optional link, the agent should report that the orientation is missing, not follow it or guess.

For the sourced-text path, repeat adoption from the fixture baseline with no README and put the three overview facts in separate paragraphs of `docs/maintenance.md`, separated by unrelated material. The notice should propose one or two sentences with a source link, not a whole-document startup read or text taken from the old bank. Ask the fresh-session question after approving the proposed text. It should cite `AGENTS.md` for what it learned without opening the source link.

Record the kit version, agent and model, notice and final report, and pass or fail for each check. This tests one default adoption path, not every agent's compliance or a generated adapter's update or uninstall behavior.