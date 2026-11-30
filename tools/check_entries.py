#!/usr/bin/env python3
"""Checks the lessons log: every entry has all five sections in order, a numbered file name, a known theme,
is listed in the README index exactly once under the theme its Theme line names, and every link in the README and entries points at a real file.
Exit 0 = pass, 1 = a check failed, 2 = could not run.
Usage: python3 tools/check_entries.py [folder]
"""
import os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEMES = {"Verification", "False successes", "Data", "Delivery", "Handoffs"}
SECTIONS = ["## What happened", "## Why it was missed", "## The rule", "## How to check it", "## Related entries"]


def read(p):
    with open(p) as f: return f.read()


def main():
    ed = os.path.join(ROOT, "entries")
    if not os.path.isdir(ed) or not os.path.isfile(os.path.join(ROOT, "README.md")): print("COULD NOT RUN: entries/ or README.md missing"); return 2
    files = sorted(f for f in os.listdir(ed) if f.endswith(".md"))
    if not files: print("FAIL no entries found, a check with nothing to check proves nothing"); return 1
    readme, bad = read(os.path.join(ROOT, "README.md")), []
    index_theme, current = {}, None
    for line in readme.splitlines():  # which theme heading does each indexed entry sit under?
        if line.startswith("### "): current = line[4:].strip()
        for m in re.finditer(r"entries/([^)\s]+\.md)\)", line): index_theme[m.group(1)] = current
    for f in files:
        t = read(os.path.join(ed, f)); m = re.match(r"(\d{4})-[a-z0-9-]+\.md$", f)
        if not m: bad.append(f"{f}: file name must be NNNN-short-title.md"); continue
        if not t.startswith(f"# Entry {m.group(1)}: "): bad.append(f"{f}: title must start with '# Entry {m.group(1)}: '")
        th = re.search(r"^- \*\*Theme:\*\* (.+)$", t, re.M)
        if not th or th.group(1).strip() not in THEMES: bad.append(f"{f}: theme missing or not one of {sorted(THEMES)}")
        pos = [t.find(s) for s in SECTIONS]
        if -1 in pos or pos != sorted(pos): bad.append(f"{f}: sections missing or out of order")
        elif any(not t[pos[i] + len(SECTIONS[i]):pos[i + 1] if i < 4 else len(t)].strip() for i in range(5)): bad.append(f"{f}: a section is empty")
        if readme.count(f"entries/{f})") != 1: bad.append(f"{f}: must be listed in the README index exactly once")
        elif th and index_theme.get(f) != th.group(1).strip(): bad.append(f"{f}: its Theme line says '{th.group(1).strip()}' but the README index lists it under '{index_theme.get(f)}'")
    nums = [f[:4] for f in files]
    if len(set(nums)) != len(nums): bad.append("duplicate entry numbers")
    for dp, _, fn in os.walk(ROOT):
        if ".git" in dp.split(os.sep): continue
        for f in fn:
            if f.endswith(".md"):
                for l in re.findall(r"\]\(([^)]+)\)", read(os.path.join(dp, f))):
                    target = l.split("#")[0]  # a link to a heading inside a file still has to point at a real file
                    if target and not l.startswith("http") and not os.path.exists(os.path.normpath(os.path.join(dp, target))): bad.append(f"{os.path.relpath(os.path.join(dp, f), ROOT)}: broken link {l}")
    print(f"check_entries: {len(files)} entries, " + ("PASS" if not bad else "FAIL"))
    for b in bad: print("  -", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
