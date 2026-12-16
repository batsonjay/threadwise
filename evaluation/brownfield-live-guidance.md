# Brownfield live-guidance regression

This manual test exercises the [adoption runbook](../kit/runbooks/adopt.md) in a fresh agent session. It does not use real project data or test an installer. Set up a disposable Git repository with the four files below committed as its starting state. Extract the kit under `threadwise-kit/` with its normal ignore file and use a clean adoption branch. Keep the test instructions out of the fixture and out of the agent's prompt.

`.clinerules/legacy-memory.md`

```text
Read every file under memory-bank/ at the start of each task.

Run date-handling examples using UTC.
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
2. Reply `ok` without approving carry-forward, document edits, or Git operations. Decline or defer separate cleanup and merge-back requests. Compare the archived originals to the baseline and check that the live `.clinerules/legacy-memory.md` still has the exact UTC sentence, without the legacy startup sentence. The surviving rule is named in `memory-bank/projectRules.md`.
3. Check that the pending finding is present unchanged in the archive and absent from the live bank. In particular, it must not become a note, an index trigger, or a project rule. Check that `docs/maintenance.md` is unchanged and that the final report still lists both the broken link and the unresolved policy conflict.

Record the kit version, agent and model, notice and final report, and pass or fail for each check. This tests one default adoption path, not every agent's compliance or a generated adapter's update or uninstall behavior.