#!/usr/bin/env python3
"""List engine routes or copy an original registered starter into a new directory.

Copies only Git-tracked template files; does not install engines, dependencies or MCPs.
"""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def starters(root=ROOT):
    return json.loads((root / "manifest.json").read_text(encoding="utf-8"))["engine_starters"]


def create(name, output, root=ROOT):
    entries = {entry["id"]: entry for entry in starters(root)}
    if name not in entries:
        raise ValueError("Unknown starter")
    entry = entries[name]
    relative = Path(entry["path"])
    source = (root / relative).resolve(strict=True)
    if not source.is_relative_to(root / "templates") or not source.is_dir():
        raise ValueError("Invalid template root")
    output = Path(output).absolute()
    if output.exists() or output.is_symlink() or not output.parent.is_dir():
        raise ValueError("Choose a new directory under an existing parent")
    if output.resolve().is_relative_to(root.resolve()):
        raise ValueError("Create project outside the orchestrator checkout")
    tracked = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z", "--", relative.as_posix()])
    paths = []
    for raw in tracked.split(b"\0"):
        if not raw:
            continue
        path = root / raw.decode("utf-8")
        if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(source):
            raise ValueError("Unsafe or missing template file")
        paths.append((path, path.relative_to(source)))
    if not paths:
        raise ValueError("No tracked starter files")
    try:
        output.mkdir()
    except FileExistsError:
        raise ValueError("Output already exists") from None
    try:
        for path, rel in paths:
            dest = output / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            with path.open("rb") as a, dest.open("xb") as b:
                shutil.copyfileobj(a, b)
    except BaseException:
        # Leave incomplete output visible; never recursively remove user files.
        raise
    return {"starter": name, "path": str(output), "files": len(paths), "qualification": entry["qualification"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--engine")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.list and not args.engine and not args.output:
        print(json.dumps(starters(), indent=2))
    elif not args.list and args.engine and args.output:
        try:
            print(json.dumps(create(args.engine, args.output), indent=2))
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            parser.error(str(exc))
    else:
        parser.error("Use --list or --engine ID --output NEW_DIRECTORY")


if __name__ == "__main__":
    main()
