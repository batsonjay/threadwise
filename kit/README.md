# Threadwise kit

Version: 1
Updated: 2026-12-08

This folder is temporary. Unzip it at the root of the repository that is adopting or updating Threadwise, run one agent runbook, and delete it. Its `.gitignore` keeps it out of version control. The kit version is in `VERSION`, added when a release is built; if `VERSION` is absent, this is an unreleased local build.

Nothing here is active guidance. Templates carry inert names (a `.tmpl` suffix, and `dot-` in place of a leading `.`) so coding agents do not load them as instructions. Runbooks are written for the agent; the human guide is [Getting started](https://github.com/batsonjay/threadwise/blob/main/docs/getting-started.md).

## Say to your agent

| Purpose | Phrase |
|---|---|
| Adopt Threadwise in this repository | `Adopt Threadwise using threadwise-kit/runbooks/adopt.md` |
| Update an existing installation | `Update Threadwise using threadwise-kit/runbooks/update.md` |

Uninstalling needs no kit. An adopted repository carries its own runbook: `Uninstall Threadwise using threadwise-pre-start-archive/threadwise-uninstall-README.md`.

## Contents

- `runbooks/`: one-time operations for an agent (adopt, update).
- `templates/`: files those runbooks install, mapped in [templates/README.md](templates/README.md).
- `LICENSE`, `LICENSE-EXCEPTION`: Threadwise is GPL-3.0-only. The exception lets the installed copies of designated template files take your project's license.
