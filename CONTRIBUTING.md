# Contributing to Threadwise

Version: 4
Updated: 2026-12-09

Issues, discussions, and pull requests are welcome. Threadwise is early, and its guidance may change as first uses show what works.

The project is [batsonjay/threadwise](https://github.com/batsonjay/threadwise).

- [Open an issue](https://github.com/batsonjay/threadwise/issues/new) for a bug, a gap in a runbook, or a failed adoption step.
- [Discussions](https://github.com/batsonjay/threadwise/discussions) are for questions and experience reports that are not yet a defect.
- [Open a pull request](https://github.com/batsonjay/threadwise/compare) for a documentation, template, or adapter change.

## Contributor license agreement

Issues and discussions do not require a signature. Wording in an issue is not a contribution to the repository. Do not expect it to be copied in unless its author submits it in a signed pull request.

A pull request is not merged until its author has signed the [Threadwise Individual Contributor License Agreement](https://gist.github.com/batsonjay/2cc9f79bffc46547190b3452ea8f4c53). The copy in [docs/contributor-license-agreement.md](docs/contributor-license-agreement.md) is for reading in this repository. The Gist is the text you sign. If they differ, the Gist controls.

The agreement is not a copyright assignment. You keep the copyright in what you submit. You grant Jay Batson a license to use and sublicense it, including under the project's current public terms or other terms that license permits. The public license remains GPL-3.0-only, with the [Threadwise Installation Exception](LICENSE-EXCEPTION) where that exception applies. See [LICENSE](LICENSE).

After you open a pull request, CLA assistant comments with a link to sign using your GitHub account. Signing once covers later pull requests unless the Gist changes.

## What helps

Useful reports name the repository shape (new or existing), the agent and version, the runbook step, and what the agent actually did. A diff or the announced file list is more useful than a summary.

Pull requests can change docs, templates, examples, and adapters. Keep template edits aligned with [the method](docs/method.md) and the [adoption runbook](kit/runbooks/adopt.md). A template change also bumps its marker and adds a tagged entry to [kit/CHANGES.md](kit/CHANGES.md), so existing installations can update; [project rules](memory-bank/projectRules.md#kit-changes) explain the tags. Do not copy Threadwise's own `AGENTS.md` or `memory-bank/` into `kit/templates/`; those support development of this repository.

This repository has no application or package. Review the changed files and run `python3 evaluation/check-kit.py` from the repository root to check links, template markers, and kit/license consistency. The checker uses only the Python standard library. Do not add a toolchain in a contribution unless an issue asks for one.

For changes that affect what stays live during brownfield adoption, use the [synthetic brownfield regression](evaluation/brownfield-live-guidance.md) to check the notice and the resulting files in a fresh agent session.

## Scope to avoid

Do not send changes that add a CLI, hosted service, installer, transcript collector, or automated review runner. Those are outside the current increment. Do not include credentials, private history, or material from another project.
