# Cut a Threadwise release (maintainers)

Version: 4
Updated: 2026-12-22

This repository's release procedure, invoked only by an explicit request to cut a named release, such as `cut release vX.Y.Z` or `/cut-release vX.Y.Z`. It replaces the global release workflow in this repository: there is no npm, `package.json`, or production branch. It is Threadwise development tooling, not part of the kit.

A release is an annotated tag plus a GitHub release with `threadwise-kit-vX.Y.Z.zip` attached. The zip unzips to one `threadwise-kit/` folder holding `kit/`'s contents, both license files, a `VERSION` file, and a `.gitignore` of `*`, so the folder never appears in an adopter's `git status`. Threadwise's development files, `docs/`, `examples/`, and `evaluation/` are not shipped. Starting with v1.0.0, publish stable releases by default. Use a GitHub pre-release only when the maintainer explicitly designates the version a preview. The existing `0.x` previews stay as published. Template versions are separate, per file, in each template's marker line.

## Authority

The phrase authorizes, for the stated version only: creating and pushing the annotated tag, building the zip, and creating the GitHub release with it attached. It also authorizes one commit for the release's documentation updates, after the person approves the message. It never authorizes force-pushes, merges, branch changes, deleting pushed tags or releases, or retrying a failed step without asking. On any failure, stop and report.

## Procedure

1. **Confirm scope.** Ask: "Has everything intended for vX.Y.Z been merged into `main`?" Wait for an explicit yes.
2. **Preconditions.** Stop and report if any fails:
   - the current branch is `main`, the working tree is clean, and `main` matches `origin/main` after a fetch;
   - `vX.Y.Z` exists neither locally nor on `origin` (`git tag -l vX.Y.Z`, `git ls-remote --tags origin vX.Y.Z`);
   - `python3 evaluation/check-kit.py` passes;
   - `git --version` is 2.38 or later and `gh auth status` succeeds;
   - the first section of `kit/CHANGES.md` is `## Unreleased`. If that section is missing or has no entries, ask the person to confirm the release has no kit changes before continuing; it then gets an empty section, because updates locate every installed version by its section.
3. **Draft for approval.** Present together and wait for approval:
   - release notes, written for adopters from the `Unreleased` section of `kit/CHANGES.md`, supplemented by `git log <previous tag>..HEAD` and the plan: what's new, what changed in the kit, whether the release has a `stop` entry (older installations must update to it first, then commit), and known limitations. State whether the release will publish as stable or as a preview; label it a preview in the notes only if designated as one. Point updaters to `threadwise-update` rather than repeating the change log.
   - the documentation commit: the `kit/CHANGES.md` heading change and the install-record row in step 4 (always), any optional updates such as a release line in the plan's phase notes, and the commit message, in the format under [Notes](#notes).
4. **Commit.** In `kit/CHANGES.md`, replace the heading `## Unreleased` with `## vX.Y.Z | YYYY-MM-DD`, using this version and today's date; if there was no `Unreleased` section, insert that heading above the newest release section. Leave the entries unchanged, and do not add a new `## Unreleased` heading; the next kit change adds it. Append a row to the Updates table in this repository's `memory-bank/threadwise/install.md`: today's date, from the previous row's To (or `unreleased`), to `vX.Y.Z`, and `release commit`, so `threadwise-update` here finds nothing newer. Make any other approved documentation updates, rerun the check, commit with the approved message, and push `main`. The tag must point at this commit, so the shipped kit carries its own section.
5. **Tag locally.** `git tag -a vX.Y.Z -m "vX.Y.Z"`. Do not push it yet.
6. **Build from the tag, never the working tree:**

   ```bash
   git archive --format=zip --prefix=threadwise-kit/ --add-file=LICENSE --add-file=LICENSE-EXCEPTION --add-virtual-file=threadwise-kit/VERSION:vX.Y.Z --add-virtual-file='threadwise-kit/.gitignore:*' -o /tmp/threadwise-kit-vX.Y.Z.zip vX.Y.Z:kit
   ```

   Note `--add-file` paths come from the working tree, so the clean-tree precondition is what keeps the license files identical to the tag's.
7. **Check the zip:** `python3 evaluation/check-kit.py --zip /tmp/threadwise-kit-vX.Y.Z.zip --version vX.Y.Z`. With `--version`, this also confirms that the zip's `CHANGES.md` begins with the `## vX.Y.Z |` section and has no `Unreleased` section. On failure, stop and report; the unpushed local tag can be removed with `git tag -d vX.Y.Z` once the person agrees.
8. **Publish.** `git push origin vX.Y.Z`. Write the approved notes to `/tmp/release-notes-vX.Y.Z.md` with a file tool, not a heredoc. Then create the release with the asset in one step, so no release ever lacks its zip:

   ```bash
   gh release create vX.Y.Z /tmp/threadwise-kit-vX.Y.Z.zip --verify-tag --latest --title "vX.Y.Z - <short description>" --notes-file /tmp/release-notes-vX.Y.Z.md
   ```

   For an explicitly designated preview, replace `--latest` with `--prerelease`.

9. **Verify and clean up.** Use `gh release view vX.Y.Z --json tagName,isDraft,isPrerelease,assets,url` to confirm the release is published, the pre-release flag matches the approved release type, and `threadwise-kit-vX.Y.Z.zip` is attached. For a stable release, also confirm `gh release view --json tagName` returns the new tag as Latest. Delete both `/tmp` files. Confirm the current branch is still `main`. Report the release URL.

## Notes

- **No production branch.** Nothing deploys from a branch; the kit is distributed as an asset on a GitHub release tied to a tag. The kit's README links to the human guide on `main`, so keep the guide's phrases valid for published kits or say which version changed them.
- **Pre-releases are not Latest.** An unversioned `gh release download -p 'threadwise-kit-*.zip'` selects the Latest stable release once one exists. To download a preview or another specific version, pass its tag.
- **Downloads by `threadwise-update`.** Installed repositories fetch the `threadwise-kit-<tag>.zip` asset by tag, and files under `kit/templates/` at older tags to see local edits. Never rename the asset, delete a published tag, or rewrite a tagged template; adopters' updates depend on them.
- **Release notes commit format:** `docs|chore|feat: short summary`, a few bullets, and a one-line impact statement.
