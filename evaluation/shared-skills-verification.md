# Verify shared Threadwise skills

Version: 1
Updated: 2026-12-22

Use disposable repositories and synthetic instructions only. The kit is runbook-driven: `python3 evaluation/check-kit.py` checks the artifacts, not whether an agent follows a runbook. Record the kit revision and, for live probes, the client version and model. Do not run these probes on real history or against a real release or installation.

## Adoption and upgrade cases

| Case | Check |
|---|---|
| Fresh Cline-only adoption | Five shared skills, root `CLAUDE.md` import, `AGENTS.md`, and the Cline precedence rule. No Grok Build rule, duplicate routes, or pre-start archive. |
| Brownfield adoption | Start with project conventions and an equivalent import in `CLAUDE.md`, unrelated Cline workflows, a reserved-name collision, and a generated shared skill destination. Preserve the import and unrelated files. Verify the approved collision resolution and report the generated destination as deferred; do not add a fallback route. |
| Direct upgrades from v0.1.0 and v0.1.1 | With the legacy manifest, use the extracted-kit route. Keep the original restore mappings, migrate the manifest, and retire only the three legacy Cline command files present in these versions. |
| Direct upgrade from v0.2.0 | Start Cline-only with no `CLAUDE.md` or shared skills. Backfill startup and all five skills before removing the five superseded Cline workflows. |
| Direct upgrade from v1.0.0 | Try both Grok Build-only and mixed installations. Edit one old route, leave another stock, and add an unrelated adjacent skill. Retire the stock route, preserve the edited one byte-for-byte at an inert path, and leave the unrelated file unchanged. No precedence rules should change. |
| Blocked or repeated retirement | Withhold approval or block the shared destination and verify that the old route stays and the installed version does not advance. Repeat after a successful migration and confirm that no route or backup is recreated. |
| Uninstall after upgrade | With a block-only `CLAUDE.md` backfill, confirm uninstall preserves project guidance. Restore pre-adoption originals byte-for-byte, and preserve inert retired-route backups without restoring those routes to discovery. |

## Fresh-session checks

Open the Cline-only adoption in Claude Code and the Grok Build desktop Agents Window without reinstalling or adding an adapter. Verify bounded startup and that all five shared commands appear in the slash menu. Check the same in a fresh Cline session. Use the adoption runbook's startup prompts; record what was discovered automatically and what was opened with a tool.

Use a harmless copy of a command skill in a disposable fixture, with the same description and conditional pointer pattern but a dummy procedure that only emits a distinctive marker. Send a question about the command, an ambiguous mention, a slash invocation, and an explicit natural-language request in separate fresh sessions. Only the last two should start the procedure. Distinguish the skill tool loading the skill from the dummy procedure starting. Cline v4.1.30 [can load matching skills automatically](https://github.com/cline/cline/blob/v4.1.30/sdk/packages/core/src/extensions/tools/definitions.ts#L774-L823); the conditional pointer is guidance, not a platform-enforced permission boundary.