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
RECORD = "core/memory-bank/threadwise/install.md.tmpl"
FILL_TEMPLATES = ("archive/README.md.tmpl", RECORD)
RECORDS = tuple(TEMPLATES + t for t in FILL_TEMPLATES)
BLOCK_TEMPLATES = ("core/AGENTS.md.tmpl", "core/CLAUDE.md.tmpl")
SHARED_SKILLS = "core/dot-claude/skills/"
OVERLAY = "adapters/cline/dot-clinerules/threadwise.md.tmpl"
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
MARKER = re.compile(r"(?:Threadwise template:|threadwise:start template=)\s*(.+?\sv\d+)\b")
RECORD_LINE = "Threadwise record:"
CHANGE_TAGS = ("replace", "suggest", "migrate", "stop")
RELEASE_TAGS = "v[0-9]*"
COMMANDS = {
    "note-learning": "memory-bank/capture.md",
    "review-history": "memory-bank/history-review.md",
    "reconcile-memory": "memory-bank/reconciliation.md",
    "threadwise-update": "memory-bank/threadwise/update.md",
    "threadwise-uninstall": "memory-bank/threadwise/uninstall.md",
}
POINTER = re.compile(r"^Only when the user explicitly asks .+?, follow (?:shared|the installed) "
                     r"\[[^\]]+\]\(([^)]+)\)\. "
                     r"A mention or question about the command is not a request to start it\.$")


def repo_files():
    out = subprocess.run(["git", "--no-pager", "ls-files", "-co", "--exclude-standard"],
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


def check_pointers(templates, problems):
    """Require one shared, intent-gated pointer per command and no legacy routes."""
    for command, procedure in COMMANDS.items():
        expected = f"{TEMPLATES}{SHARED_SKILLS}{command}/SKILL.md.tmpl"
        found = [t for t in templates if re.search(rf"/{command}(?:/SKILL)?\.md\.tmpl$", t)]
        if found != [expected]:
            problems.append(f"expected only {expected} for {command}, found {found}")
            continue
        text = read(expected)
        front, sep, body = text[4:].partition("\n---\n")
        fields = front.splitlines()
        if (not text.startswith("---\n") or not sep or f"name: {command}" not in fields
                or "disable-model-invocation: true" not in fields
                or not any(line.startswith("description: ") and "only when explicitly requested" in line
                           for line in fields)):
            problems.append(f"shared skill needs name, explicit-request description, and disable-model-invocation: {expected}")
        lines = [line for line in body.splitlines()
                 if line.strip() and not line.startswith("<!-- Threadwise template: ")]
        m = POINTER.fullmatch(lines[0]) if len(lines) == 1 else None
        dest = installed_path(expected)
        if not m or os.path.normpath(os.path.join(os.path.dirname(dest), m.group(1))) != procedure:
            problems.append(f"shared skill needs one conditional pointer to {procedure}: {expected}")

    retired = [f".clinerules/workflows/{name}.md" for name in (*COMMANDS, "cut-release", "kit-change")]
    retired += [f".cursor/skills/{name}/SKILL.md" for name in COMMANDS]
    for path in retired:
        if os.path.lexists(path):
            problems.append(f"retired command route is still live: {path}")


def check_dogfood(templates, problems):
    """This repository is an installation: its copies match every core and adapter template."""
    installed = []
    for tmpl in templates:
        rel = tmpl[len(TEMPLATES):]
        if not rel.startswith(("core/", "adapters/")):
            continue
        live = installed_path(tmpl)
        installed.append(live)
        if not os.path.isfile(live):
            problems.append(f"dogfood missing installed file: {live}")
        elif rel == RECORD:
            if "{{" in read(live) or RECORD_LINE not in read(live):
                problems.append(f"dogfood install record unfilled or missing its format line: {live}")
        elif rel in BLOCK_TEMPLATES:
            block = marked_block(read(live))
            if not block or block != marked_block(read(tmpl)):
                problems.append(f"dogfood {live} block != kit template block")
        elif rel != OVERLAY and read(live) != read(tmpl):
            problems.append(f"dogfood drift: {live} != {tmpl}")

    record = installed_path(TEMPLATES + RECORD)
    if os.path.isfile(record):
        text = read(record)
        created = re.search(r"^## Created\n(.*?)^## ", text, flags=re.S | re.M)
        listed = [l.strip() for l in (created.group(1) if created else "").splitlines() if l.strip()]
        for path in listed:
            if not os.path.exists(path):
                problems.append(f"install record lists a missing file: {path}")
        for path in installed:
            if path not in listed:
                problems.append(f"install record Created list lacks: {path}")

    overlay_tmpl = read(TEMPLATES + OVERLAY)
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
        if t == TEMPLATES + RECORD:
            if RECORD_LINE not in text or "Threadwise template" in text:
                problems.append(f"the install record carries a record format line, not a template marker: {t}")
        elif not t.startswith(TEMPLATES + "project/") and not os.path.basename(t).startswith("dot-"):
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
    check_pointers(templates, problems)
    check_dogfood(templates, problems)
    check_changes(templates, problems)
    return listed


def git(*args):
    out = subprocess.run(["git", "--no-pager", *args], capture_output=True, text=True)
    return out.stdout if out.returncode == 0 else None


def unreleased_entries(tag):
    """(tag, backticked paths, line) for each entry in the first section, when it is not the last release's.

    The first section is `## Unreleased`, or, between the release procedure's heading rename and
    the tag, `## vX.Y.Z | YYYY-MM-DD` for the version being released. A `replace` entry names its
    paths before its " - " description; only those count.
    """
    sections = re.split(r"^## ", read("kit/CHANGES.md"), flags=re.M)[1:]
    if not sections or sections[0].startswith(tag + " "):
        return None
    head, *lines = sections[0].splitlines()
    if head.strip() != "Unreleased" and not re.fullmatch(r"v\d+\.\d+\.\d+ \| \d{4}-\d{2}-\d{2}", head.strip()):
        return []
    entries = []
    for line in lines:
        if line.startswith("- "):
            kind = line[2:].split(":")[0]
            named = line.split(" - ")[0] if kind == "replace" else line
            entries.append((kind, set(re.findall(r"`([^`\s]+)`", named)), line))
    return entries


def check_changes(templates, problems):
    """Compare by installed path, including templates that changed groups but not destinations."""
    tag = (git("describe", "--tags", "--abbrev=0", "--match", RELEASE_TAGS) or "").strip()
    if not tag:
        problems.append(f"no release tag matching {RELEASE_TAGS} is reachable; fetch tags (git fetch --tags)")
        return
    entries = unreleased_entries(tag)
    if entries is None:
        entries = []
    for kind, _, line in entries:
        if kind not in CHANGE_TAGS:
            problems.append(f"CHANGES.md entry without a valid tag: {line[:60]}")

    then = {installed_path(f): f for f in (git("ls-tree", "-r", "--name-only", tag, TEMPLATES) or "").splitlines()
            if f.endswith(".tmpl")}
    now = {installed_path(t): t for t in templates}
    if len(now) != len(templates):
        problems.append("multiple kit templates map to the same installed path")
    for path in sorted(now.keys() | then.keys()):
        t = now.get(path, then.get(path))
        old = git("show", f"{tag}:{then[path]}") if path in then else None
        new = read(t) if path in now else None
        if old == new and then.get(path) == now.get(path):
            continue
        if old is not None and new is not None:
            old_m, new_m = MARKER.search(old), MARKER.search(new)
            if new_m and old_m and old_m.group(1) == new_m.group(1):
                problems.append(f"changed since {tag} without a marker bump: {t}")
        record = t in RECORDS
        marked = new is not None and not record and MARKER.search(new)
        if new is None or record or not (marked or t.startswith(TEMPLATES + "project/")):
            fitting = ("migrate",)
        elif marked:
            fitting = ("replace",)
        else:
            fitting = ("suggest", "migrate")
        if not any(kind in fitting and path in paths for kind, paths, _ in entries):
            problems.append(f"changed since {tag}: kit/CHANGES.md needs a {' or '.join(fitting)} entry naming `{path}`")


def check_zip(zip_path, version, listed, problems):
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if not n.endswith("/")]
        if {n.split("/")[0] for n in names} != {"threadwise-kit"}:
            problems.append("zip must contain exactly one top-level threadwise-kit/ folder")
        for required in ("VERSION", ".gitignore", "LICENSE", "LICENSE-EXCEPTION", "README.md", "CHANGES.md",
                         "runbooks/adopt.md", "runbooks/update.md", "templates/README.md"):
            if "threadwise-kit/" + required not in names:
                problems.append(f"zip missing threadwise-kit/{required}")
        if "threadwise-kit/.gitignore" in names and z.read("threadwise-kit/.gitignore").decode().strip() != "*":
            problems.append("zip .gitignore must contain only *")
        if version and "threadwise-kit/VERSION" in names:
            found = z.read("threadwise-kit/VERSION").decode().strip()
            if found != version:
                problems.append(f"zip VERSION is {found}, expected {version}")
        if version and "threadwise-kit/CHANGES.md" in names:
            heads = re.findall(r"^## (.*)$", z.read("threadwise-kit/CHANGES.md").decode(), flags=re.M)
            if not heads or not heads[0].startswith(version + " | "):
                problems.append(f"zip CHANGES.md must begin with a '## {version} | YYYY-MM-DD' section")
            if any(h.strip() == "Unreleased" for h in heads):
                problems.append("zip CHANGES.md still has an Unreleased section")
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
