#!/usr/bin/env python3
"""Check pinned Gitlinks, license notices and denylisted license types."""
import configparser
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def audit():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    config = configparser.ConfigParser()
    config.read(ROOT / ".gitmodules", encoding="utf-8")
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    failures = []
    gitlinks = {}
    proc = subprocess.run(["git", "ls-tree", "-r", "HEAD", "external"], cwd=ROOT, text=True, capture_output=True)
    if proc.returncode:
        failures.append("cannot inspect Gitlinks: " + proc.stderr.strip())
    else:
        for line in proc.stdout.splitlines():
            prefix, path = line.split("\t", 1)
            mode, kind, sha = prefix.split()
            gitlinks[path] = (mode, kind, sha)
    paths = {entry["path"] for entry in manifest["submodules"]}
    if set(gitlinks) != paths:
        failures.append("Gitlink paths do not match manifest")
    for entry in manifest["submodules"]:
        path, sha = entry["path"], entry["commit"]
        if entry["license"] != "MIT":
            failures.append("disallowed submodule license: " + path)
        if gitlinks.get(path) != ("160000", "commit", sha):
            failures.append("incorrect Gitlink: " + path)
        section = 'submodule "' + path + '"'
        if section not in config or config[section].get("path") != path or config[section].get("url") != entry["url"]:
            failures.append("incorrect .gitmodules: " + path)
        name = entry["name"]
        match = re.search(r"(?m)^## " + re.escape(name) + r"\s*\n.*?\x60\x60\x60text\n(.*?)\n\x60\x60\x60", notices, re.DOTALL)
        if not match:
            failures.append("missing exact upstream license in notices: " + name)
        else:
            local = ROOT / path / "LICENSE"
            if local.is_file() and local.read_text(encoding="utf-8").strip() != match.group(1).strip():
                failures.append("license drift vs pinned submodule: " + name)
    # Scope: code authored here; fully examining external dependencies needs a separate audit.
    for path in (ROOT / "pipelines").glob("*.py"):
        if re.search(r"(?i)\b(?:GPL-\d|AGPL-\d)\b", path.read_text(encoding="utf-8")):
            failures.append("prohibited license reference in authored pipeline: " + str(path))
    return failures

if __name__ == "__main__":
    errors = audit()
    print(json.dumps({"status": "pass" if not errors else "fail", "errors": errors}, indent=2))
    sys.exit(bool(errors))
