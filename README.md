# Threadwise

Version: 5
Updated: 2026-12-14

Shared context and learned guidance for coding agents.

Help the next agent start wiser.

Threadwise helps individual developers and small-to-mid-sized teams carry useful project understanding and experience across coding-agent sessions and tools. Keep context in the repository, give agents selective routes to authoritative guidance, and turn costly experience into approved lessons that change future actions.

The public project is early in adoption, and its implementation and guidance may change quickly as initial deployments inform improvements.

## Project status

The first increment is a documentation-and-template product with greenfield and brownfield adoption runbooks, starting with Cline, Claude Code, and Grok Build (formerly Cursor). It will cover exploring the method, complete adoption, maintenance, manual updates, and removal without requiring a hosted service or a new delivery workflow.

An adoption kit and agent runbooks now exist. They have not yet been verified against fixture repositories or exercised across both agents, so treat them as a preview. Do not copy this repository's own agent instructions and memory bank into your project; adopt through the kit. The [product direction and implementation plan](docs/Threadwise-project.md) describes the remaining work.

The project lives at [github.com/batsonjay/threadwise](https://github.com/batsonjay/threadwise). File an [issue](https://github.com/batsonjay/threadwise/issues) or start a [discussion](https://github.com/batsonjay/threadwise/discussions) from there. A pull request requires the [contributor license agreement](docs/contributor-license-agreement.md). See [CONTRIBUTING](CONTRIBUTING.md) before opening one.

## Start here

**[Choose a Threadwise kit version](https://github.com/batsonjay/threadwise/tags).** Click **Downloads** beside the version you want, then choose `threadwise-kit-vX.Y.Z.zip`, not **Source code (zip)**.

Is your team using several coding agents, with memory that keeps growing and agents that repeat the same mistakes? Read [Getting started](docs/getting-started.md): who Threadwise is for, and how to adopt it in a few steps.

- [The method](docs/method.md): what Threadwise is and how the learning lifecycle works.
- [Synthetic walkthroughs](examples/README.md) of adoption, history review, and curation.
- [Kit source (for contributors)](kit/README.md): the runbooks and templates packaged in the kit ZIP. Maintainers release it with the [release procedure](docs/release.md).

## License

Threadwise is licensed under the GNU General Public License version 3 only. See [LICENSE](LICENSE). There is no "or any later version" option. The SPDX identifier is `GPL-3.0-only`.

The [Threadwise Installation Exception](LICENSE-EXCEPTION) is an additional permission under GPLv3 section 7. It applies only to installed copies of files designated there as installable scaffold files. A downstream project that uses Threadwise keeps its own license for those installed copies. The exception does not relicense Threadwise itself, and it does not let anyone remove Threadwise's license notices from a copy or modified version of this project.

The designated installable scaffold files are the templates listed in the exception. The downstream permission applies only to those files; Threadwise's documentation, examples, and its own development memory remain under GPLv3 alone.

No package or executable installer is provided in this increment; the kit is a zip of plain files.
