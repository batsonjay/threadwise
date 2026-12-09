#!/usr/bin/env python3
"""Maintainer checks for the Threadwise kit. Standard library only.

Usage:
  python3 evaluation/check-kit.py                       check the repository
  python3 evaluation/check-kit.py --zip FILE [--version vX.Y.Z]
                                                        also check a built kit zip
Exit status is 0 when every check passes.
"""
import argparse
import os
import re
import subprocess
import sys
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEMPLATES = "kit/templates/"
LIVE_NAMES = {"AGENTS.md", "CLAUDE.md", "SKILL.md"}
FILL_TEMPLATES = ("archive/README.md.tmpl", "archive/install-manifest.md.tmpl")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def repo_files():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"],
                         capture_output=True, text=True, check=True).stdout
    return [f for f in out.splitlines() if os.path.isfile(f)]


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`]*`", "", text)


def links(text):
    for m in LINK.finditer(strip_code(text)):
        target = m.group(1)
        path = target.split("#")[0]
        if path and not path.startswith(("http:", "https:", "mailto:")) and "{{" not in path:
            yield target, path


def installed_path(template):
    parts = template[len(TEMPLATES):].split("/")
    n = 2 if parts[0] == "adapters" else 1
    group, rest = "/".join(parts[:n]), parts[n:]
    rest[-1] = rest[-1][: -len(".tmpl")]
    rest = ["." + s[4:] if s.startswith("dot-") else s for s in rest]
    if group == "archive":
        rest.insert(0, "threadwise-pre-start-archive")
    return "/".join(rest)


def bad_segment(seg):
    return seg in LIVE_NAMES or (seg.startswith(".") and seg != ".gitignore")


def marked_block(text):
    start = text.find("<!-- threadwise:start")
    end = text.find("<!-- threadwise:end -->")
    if start < 0 or end < 0:
        return None
    return text[start:end + len("<!-- threadwise:end -->")]


def check_dogfood(problems):
    """Live protocol must match the kit a third party would install."""
    copies = [
        "core/memory-bank/README.md.tmpl",
        "core/memory-bank/capture.md.tmpl",
        "core/memory-bank/reconciliation.md.tmpl",
        "core/memory-bank/pending/README.md.tmpl",
        "core/memory-bank/history-review.md.tmpl",
        "adapters/claude-code/CLAUDE.md.tmpl",
        "adapters/claude-code/dot-claude/skills/note-learning/SKILL.md.tmpl",
        "adapters/claude-code/dot-claude/skills/reconcile-memory/SKILL.md.tmpl",
        "adapters/claude-code/dot-claude/skills/review-history/SKILL.md.tmpl",
        "adapters/cline/dot-clinerules/workflows/note-learning.md.tmpl",
        "adapters/cline/dot-clinerules/workflows/reconcile-memory.md.tmpl",
        "adapters/cline/dot-clinerules/workflows/review-history.md.tmpl",
    ]
    for rel in copies:
        tmpl = TEMPLATES + rel
        live = installed_path(tmpl)
        if not os.path.isfile(live):
            problems.append(f"dogfood missing installed protocol file: {live}")
        elif read(live) != read(tmpl):
            problems.append(f"dogfood drift: {live} != {tmpl}")

    agents = marked_block(read("AGENTS.md"))
    kit_agents = marked_block(read(TEMPLATES + "core/AGENTS.md.tmpl"))
    if not agents or agents != kit_agents:
        problems.append("dogfood AGENTS.md block != kit template block")

    overlay_tmpl = read(TEMPLATES + "adapters/cline/dot-clinerules/threadwise.md.tmpl")
    overlay = read(".clinerules/threadwise.md")
    prefix = overlay_tmpl if overlay_tmpl.endswith("\n") else overlay_tmpl + "\n"
    if not overlay.startswith(prefix):
        problems.append("dogfood drift: .clinerules/threadwise.md does not start with the kit template")
    extra = overlay[len(prefix):].strip()
    if "docs/release.md" not in extra or extra.count("\n") > 2:
        problems.append("dogfood overlay addition must be only the cut-release paragraph")

    vestiges = ("rebalance memory bank", "rebalance context and progress", "rebalance older history",
                "update memory bank", "dry memory update", "reconcile memory bank")
    scan = ["AGENTS.md", "CLAUDE.md", ".clinerules/threadwise.md", "memory-bank/README.md",
            "memory-bank/INDEX.md", "memory-bank/capture.md", "memory-bank/reconciliation.md",
            "memory-bank/history-review.md", "memory-bank/projectRules.md"]
    for path in scan:
        text = read(path)
        for phrase in vestiges:
            if phrase in text:
                problems.append(f"old memory-command vestige in {path}: {phrase}")


def check_repo(problems):
    files = repo_files()
    docs = [f for f in files if f.endswith((".md", ".tmpl"))] + ["LICENSE-EXCEPTION"]
    templates = sorted(f for f in files if f.startswith(TEMPLATES) and f.endswith(".tmpl"))

    for f in docs:
        if "\u2014" in read(f) or "\u2013" in read(f):
            problems.append(f"em- or en-dash: {f}")

    for f in docs:
        if f.endswith(".tmpl"):
            continue
        for target, path in links(read(f)):
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), path))):
                problems.append(f"broken link: {f} -> {target}")

    adopted = {installed_path(t) for t in templates}
    for t in templates:
        dest = installed_path(t)
        for target, path in links(read(t)):
            p = os.path.normpath(os.path.join(os.path.dirname(dest), path))
            if p not in adopted and not any(a.startswith(p + "/") for a in adopted):
                problems.append(f"broken link once installed: {t} ({dest}) -> {target}")

    for t in templates:
        text = read(t)
        fill = t.startswith(TEMPLATES + "project/") or t.endswith(FILL_TEMPLATES)
        if "{{" in text and not fill:
            problems.append(f"placeholder in a verbatim template: {t}")
        if not t.startswith(TEMPLATES + "project/") and not os.path.basename(t).startswith("dot-"):
            if "Threadwise template" not in text and "threadwise:start" not in text:
                problems.append(f"missing Threadwise template marker: {t}")

    for f in files:
        if f.startswith("kit/") and any(bad_segment(s) for s in f.split("/")):
            problems.append(f"live name in kit/: {f}")

    listed = set(re.findall(r"^- (kit/templates/\S+)$", read("LICENSE-EXCEPTION"), flags=re.M))
    for t in sorted(set(templates) - listed):
        problems.append(f"template not designated in LICENSE-EXCEPTION: {t}")
    for t in sorted(listed - set(templates)):
        problems.append(f"LICENSE-EXCEPTION lists a missing file: {t}")
    check_dogfood(problems)
    return listed


def check_zip(zip_path, version, listed, problems):
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if not n.endswith("/")]
        if {n.split("/")[0] for n in names} != {"threadwise-kit"}:
            problems.append("zip must contain exactly one top-level threadwise-kit/ folder")
        for required in ("VERSION", ".gitignore", "LICENSE", "LICENSE-EXCEPTION", "README.md",
                         "runbooks/adopt.md", "runbooks/update.md", "templates/README.md"):
            if "threadwise-kit/" + required not in names:
                problems.append(f"zip missing threadwise-kit/{required}")
        if "threadwise-kit/.gitignore" in names and z.read("threadwise-kit/.gitignore").decode().strip() != "*":
            problems.append("zip .gitignore must contain only *")
        if version and "threadwise-kit/VERSION" in names:
            found = z.read("threadwise-kit/VERSION").decode().strip()
            if found != version:
                problems.append(f"zip VERSION is {found}, expected {version}")
        for n in names:
            if any(bad_segment(s) for s in n.split("/")[1:]):
                problems.append(f"live name in zip: {n}")
        shipped = {n[len("threadwise-kit/"):] for n in names if n.endswith(".tmpl")}
        expected = {t[len("kit/"):] for t in listed}
        for t in sorted(expected - shipped):
            problems.append(f"designated template missing from zip: {t}")
        for t in sorted(shipped - expected):
            problems.append(f"undesignated template in zip: {t}")
        return len(names)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--zip", help="built threadwise-kit zip to check")
    parser.add_argument("--version", help="expected VERSION in the zip, such as v0.1.0")
    args = parser.parse_args()
    zip_path = os.path.abspath(args.zip) if args.zip else None
    os.chdir(ROOT)

    problems = []
    listed = check_repo(problems)
    print(f"repository: {len(listed)} designated templates checked")
    if zip_path:
        count = check_zip(zip_path, args.version, listed, problems)
        print(f"zip: {count} files checked in {os.path.basename(zip_path)}")

    for p in problems:
        print(f"FAIL {p}")
    print("PASS" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
