#!/usr/bin/env python3
"""Opt-in external asset adapters. Never fetch or install runtime components."""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

if __package__:
    from .validate_assets import validate_glb, validate_png
else:
    from validate_assets import validate_glb, validate_png

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "external_adapters.json"


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else _hash(stream)


def _hash(stream):
    h = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(chunk)
    return h.hexdigest()


def check_source(path, entry):
    """Check tracked source identity; build outputs remain an operator trust boundary."""
    path = path.resolve(strict=True)
    if path.is_relative_to(ROOT) or ROOT.is_relative_to(path):
        raise ValueError("External runtime must be outside orchestrator tree")
    head = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    if head != entry["commit"]:
        raise ValueError("External source pin differs from registry")
    status = subprocess.check_output(["git", "-C", str(path), "status", "--porcelain", "--untracked-files=no"], text=True)
    if status.strip():
        raise ValueError("External checkout has modified tracked files")
    if sha256(path / "LICENSE") != entry["license_sha256"]:
        raise ValueError("External source LICENSE differs from registry")
    return path


def _run(cmd, cwd, timeout=120, env=None):
    subprocess.run([str(x) for x in cmd], cwd=cwd, timeout=timeout, check=True, env=env)


def _publish(source, output):
    # Exclusive creation, with cleanup only of the file created by this call.
    with output.open("xb") as out:
        try:
            with source.open("rb") as inp:
                shutil.copyfileobj(inp, out)
        except BaseException:
            out.close()
            output.unlink()
            raise


def _output_path(output, suffix):
    output = output.absolute()
    if output.suffix.lower() != suffix or output.exists() or output.is_symlink():
        raise ValueError(f"Expected a new {suffix} output path")
    if not output.parent.is_dir():
        raise ValueError("Output parent must already exist")
    return output


def pixelorama(source, inp, output, scale=1):
    entry = json.loads(REGISTRY.read_text())["pixelorama"]
    source = check_source(source, entry)
    if not 1 <= scale <= 8:
        raise ValueError("Scale must be within 1..8")
    inp = inp.resolve(strict=True)
    output = _output_path(output, ".png")
    original = validate_png(inp, 4096, True)
    if max(original["width"], original["height"]) * scale > 4096:
        raise ValueError("Scaled image would exceed 4096 pixels")
    godot = shutil.which("godot")
    if not godot:
        raise ValueError("Godot executable required")
    with tempfile.TemporaryDirectory(prefix="gbd-pixelorama-") as work:
        target = Path(work) / "result.png"
        # Prevent upstream app preferences from being written to the user's usual profile.
        env = dict(os.environ, XDG_DATA_HOME=work, XDG_CONFIG_HOME=work, XDG_CACHE_HOME=work)
        _run([godot, "--headless", "--path", source, "--quit", "--", "--export",
              "--scale", str(scale), "--output", target, inp], work, env=env)
        metrics = validate_png(target, 4096, True)
        if (metrics["width"], metrics["height"]) != (original["width"] * scale, original["height"] * scale):
            raise ValueError("Unexpected exported dimensions")
        _publish(target, output)
    return {"adapter": "pixelorama", "source_commit": entry["commit"], "output_sha256": sha256(output), **metrics}


def sculta(source, inp, output, max_triangles=100000):
    entry = json.loads(REGISTRY.read_text())["sculta"]
    source = check_source(source, entry)
    output = _output_path(output, ".glb")
    inp = inp.resolve(strict=True)
    if inp.suffix != ".sculta" or inp.stat().st_size > 64 * 1024:
        raise ValueError("Expected a bounded .sculta input")
    executable = source / "target" / "release" / ("sculta.exe" if os.name == "nt" else "sculta")
    if not executable.is_file():
        raise ValueError("Build the pinned Sculta CLI from source first")
    with tempfile.TemporaryDirectory(prefix="gbd-sculta-") as work:
        target = Path(work) / "result.glb"
        scene = Path(work) / "input.sculta"
        shutil.copyfile(inp, scene)
        _run([executable, "eval", "--out", target, scene], work)
        metrics = validate_glb(target, max_triangles)
        _publish(target, output)
    return {"adapter": "sculta", "source_commit": entry["commit"], "binary_sha256": sha256(executable), "output_sha256": sha256(output), **metrics}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="adapter", required=True)
    for name in ("pixelorama", "sculta"):
        a = sub.add_parser(name)
        a.add_argument("--source", type=Path, required=True)
        a.add_argument("--input", type=Path, required=True)
        a.add_argument("--output", type=Path, required=True)
        if name == "pixelorama":
            a.add_argument("--scale", type=int, default=1)
        else:
            a.add_argument("--max-triangles", type=int, default=100000)
    args = p.parse_args()
    try:
        res = (pixelorama(args.source, args.input, args.output, args.scale) if args.adapter == "pixelorama"
               else sculta(args.source, args.input, args.output, args.max_triangles))
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        p.exit(1, f"Adapter failed: {exc}\n")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
