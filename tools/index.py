#!/usr/bin/env python3
"""Checks every skill and writes index.json, the one file Praecise Code's skills service reads.

    python3 tools/index.py          write it
    python3 tools/index.py --check  fail when it is not what the folders hold
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLATFORMS = {"linux-x86_64", "linux-aarch64", "macos-aarch64", "macos-x86_64", "windows-x86_64"}
HEAD = re.compile(r'---\nname: ([a-z0-9][a-z0-9-]{0,62}[a-z0-9])\ndescription: (".*")\n---\n')
PART = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]*")


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def skill(folder, only):
    def bad(why):
        raise SystemExit(f"{folder.relative_to(ROOT)}: {why}")

    main = folder / "SKILL.md"
    head = HEAD.match(main.read_text()) if main.is_file() else None
    if not head:
        bad("SKILL.md starts with its name and its description in quotes")
    if head[1] != folder.name:
        bad(f"it names itself {head[1]}")
    description = json.loads(head[2])
    if not 20 <= len(description) <= 1024:
        bad("the description is 20 to 1,024 characters")
    files = []
    for path in sorted(folder.rglob("*")):
        inside = path.relative_to(folder)
        if path.is_symlink():
            bad(f"{inside} is a link")
        if path.is_dir():
            continue
        if len(inside.parts) > 5 or not all(PART.fullmatch(p) for p in inside.parts):
            bad(f"{inside} is not a plain path")
        files.append({"path": inside.as_posix(), "content": path.read_text()})
    if sum(len(f["content"].encode()) for f in files) > 512 * 1024:
        bad("it is larger than 512 KB")
    platforms = only.get(folder.name, [])
    if not set(platforms) <= PLATFORMS:
        bad(f"its platforms are not among {sorted(PLATFORMS)}")
    digest = sha("\0".join(f"{f['path']}\0{f['content']}" for f in files))
    return {"name": folder.name, "description": description, "platforms": platforms, "sha256": digest, "files": files}


def index():
    only = json.loads((ROOT / "platforms.json").read_text())
    sets = {s: [skill(d, only) for d in sorted((ROOT / s).iterdir()) if d.is_dir()] for s in ("included", "library")}
    names = [s["name"] for each in sets.values() for s in each]
    twice = {n for n in names if names.count(n) > 1}
    if twice:
        raise SystemExit(f"used twice: {sorted(twice)}")
    if set(only) - set(names):
        raise SystemExit(f"platforms.json names no such skill: {sorted(set(only) - set(names))}")
    return json.dumps(sets, indent=1, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    text, out = index(), ROOT / "index.json"
    if "--check" in sys.argv:
        raise SystemExit(0 if out.is_file() and out.read_text() == text else "index.json is out of date: run python3 tools/index.py")
    out.write_text(text)
    print({k: len(v) for k, v in json.loads(text).items()}, len(text), "bytes")
