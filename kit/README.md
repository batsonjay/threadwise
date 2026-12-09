# Threadwise kit

Version: 2
Updated: 2026-12-09

This folder is temporary. Unzip it at the root of the repository that is adopting Threadwise (an installed repository's `threadwise-update` command fetches it for you), run one agent runbook, and delete it. Its `.gitignore` keeps it out of version control. The kit version is in `VERSION`, added when a release is built; if `VERSION` is absent, this is an unreleased local build.

Nothing here is active guidance. Templates carry inert names (a `.tmpl` suffix, and `dot-` in place of a leading `.`) so coding agents do not load them as instructions. Runbooks are written for the agent; the human guide is [Getting started](https://github.com/batsonjay/threadwise/blob/main/docs/getting-started.md).

## Say to your agent

| Purpose | Phrase |
|---|---|
| Adopt Threadwise in this repository | `Adopt Threadwise using threadwise-kit/runbooks/adopt.md` |
| Update an existing installation | `threadwise-update`, or with this kit unzipped: `Update Threadwise using threadwise-kit/runbooks/update.md` |

An installation without `memory-bank/threadwise/update.md` comes from an older kit and lacks `threadwise-update`: unzip this kit and use the second phrase once. Uninstalling needs no kit: an adopted repository carries `threadwise-uninstall`.

## Contents

- `runbooks/`: one-time operations for an agent (adopt, update).
- `CHANGES.md`: what each release changed, tagged so an update can leap over releases or stop where it must.
- `templates/`: files those runbooks install, mapped in [templates/README.md](templates/README.md).
- `LICENSE`, `LICENSE-EXCEPTION`: Threadwise is GPL-3.0-only. The exception lets the installed copies of designated template files take your project's license.
