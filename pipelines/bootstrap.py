#!/usr/bin/env python3
"""Inspect installed tools, checked-out submodules, and manifest consistency."""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="Fail if required tools or pinned submodules are missing")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    tools = {}
    for name in ("git", "node", "npx", "uv", "ffmpeg", "blender", "godot", "unity", "aseprite", "cargo"):
        tools[name] = shutil.which(name)
    tools["python"] = sys.executable
    missing = []
    for sub in manifest["submodules"]:
        path = ROOT / sub["path"]
        if not path.is_dir() or not any(path.iterdir()):
            missing.append(sub["path"])
    mismatches = []
    if tools["git"]:
        try:
            proc = subprocess.run(["git", "submodule", "status"], cwd=ROOT, text=True, capture_output=True, timeout=20, check=False)
            if proc.returncode:
                mismatches.append("git submodule status failed: " + proc.stderr.strip())
            else:
                mismatches = [line for line in proc.stdout.splitlines() if line.startswith(("-", "+", "U"))]
        except (OSError, subprocess.TimeoutExpired) as exc:
            mismatches.append(str(exc))
    required_missing = [name for name in ("git", "python") if not tools[name]]
    report = {"tools": {k: {"found": bool(v), "path": v} for k, v in tools.items()}, "required_missing": required_missing, "uninitialized_submodules": missing, "submodule_mismatches": mismatches}
    print(json.dumps(report, indent=2))
    if args.strict and (required_missing or missing or mismatches):
        print("FAIL: prerequisites/submodule initialization incomplete", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
