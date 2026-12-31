"""Opt-in, local-only reproduction of existing Godot handoffs; no installs or services.

Run from a clean checkout with trusted Godot and Blender on PATH.
Disposable original diagnostic inputs, never third-party art, models, or audio.
"""
import hashlib
import json
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
import zlib

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(args, expected=0, marker=None):
    proc = subprocess.run([str(x) for x in args], cwd=ROOT, text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    if proc.returncode != expected or (marker and marker not in proc.stdout):
        raise RuntimeError(f"{args[0]} exit={proc.returncode}: {proc.stdout[-4000:]}")
    return proc.stdout


def main():
    godot = shutil.which("godot")
    blender = shutil.which("blender")
    if not godot or not blender:
        raise SystemExit("Existing trusted Godot and Blender executables are required; no installation performed.")
    python = sys.executable
    evidence = {"python": sys.version.split()[0], "godot": run([godot, "--version"]).strip(),
                "blender": run([blender, "--version"]).splitlines()[0],
                "source_commit": run(["git", "rev-parse", "HEAD"]).strip(),
                "reproducer_sha256": digest(Path(__file__)),
                "runs": []}
    with tempfile.TemporaryDirectory(prefix="gbd-workflow-") as work:
        for i in range(2):
            folder = Path(work) / str(i)
            folder.mkdir()
            assets = folder / "assets"
            assets.mkdir()
            # Original square with alpha border, not sourced from any existing game.
            def chunk(kind, payload):
                return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload))
            raw = b"".join(b"\0" + b"".join(bytes((30, 180, 100, 255 if 2 <= x < 14 and 2 <= y < 14 else 0))
                                               for x in range(16)) for y in range(16))
            png = assets / "probe.png"
            png.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 16, 16, 8, 6, 0, 0, 0))
                            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
            # Diagnostic impulse (not music, speech, or licensed media).
            wav = assets / "probe.wav"
            with wave.open(str(wav), "wb") as output:
                output.setparams((1, 2, 24000, 0, "NONE", "not compressed"))
                output.writeframes(struct.pack("<h", 12000) + b"\x00\x00" * 4799)
            glb = assets / "probe.glb"
            expr = ("import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); "
                    "bpy.ops.mesh.primitive_cube_add(size=1); "
                    f"bpy.ops.export_scene.gltf(filepath={str(glb)!r}, export_format='GLB')")
            run([blender, "--background", "--factory-startup", "--python-expr", expr])
            result = json.loads(run([python, ROOT / "pipelines/validate_assets.py", assets, "--require-alpha"]))
            assert all(item["ok"] for item in result)
            metrics = {Path(item["path"]).name: item["metrics"] for item in result}
            assert metrics["probe.glb"]["triangles"] == 12 and metrics["probe.png"]["width"] == 16
            bad = folder / "broken.png"
            bad.write_bytes(png.read_bytes()[:-3])
            run([python, ROOT / "pipelines/validate_assets.py", bad, "--require-alpha"], expected=1)
            run([python, ROOT / "pipelines/validate_assets.py", glb, "--max-triangles", "11"], expected=1)
            narrative = json.loads(run([python, ROOT / "pipelines/validate_narrative.py", ROOT / "templates/narrative/harbor.json"]))
            projects = {}
            for target in ("godot-2d", "godot-hd2d", "godot-3d"):
                dest = folder / target
                report = json.loads(run([python, ROOT / "pipelines/create_project.py", "--engine", target, "--output", dest]))
                files = {str(p.relative_to(dest)): digest(p) for p in sorted(dest.rglob("*")) if p.is_file()}
                run([python, ROOT / "pipelines/create_project.py", "--engine", target, "--output", dest], expected=2)
                assert files == {str(p.relative_to(dest)): digest(p) for p in sorted(dest.rglob("*")) if p.is_file()}
                run([godot, "--headless", "--path", dest, "--", "--smoke"], marker="PLAYTEST PASS")
                projects[target] = {"source_files": report["files"], "source_sha256": files, "smoke": "PLAYTEST PASS",
                                    "existing_output_rejected": True}
            dest = folder / "godot-3d"
            shutil.copytree(assets, dest / "probe_assets")
            script = dest / "handoff.gd"
            script.write_text("""extends SceneTree
func _initialize():
    var p = load("res://probe_assets/probe.png")
    var m = load("res://probe_assets/probe.glb")
    var w = load("res://probe_assets/probe.wav")
    if not (p is Texture2D and p.get_width() == 16 and p.get_height() == 16 and m is PackedScene and w is AudioStreamWAV and w.get_length() > 0.19):
        quit(1)
        return
    var node = m.instantiate()
    if not is_instance_valid(node):
        quit(1)
        return
    node.free()
    print("ASSET HANDOFF PASS")
    quit(0)
""", encoding="utf-8")
            run([godot, "--headless", "--path", dest, "--editor", "--import", "--quit"])
            run([godot, "--headless", "--path", dest, "--script", script], marker="ASSET HANDOFF PASS")
            evidence["runs"].append({"assets_sha256": {p.name: digest(p) for p in sorted(assets.iterdir())},
                                     "asset_metrics": metrics, "narrative": narrative,
                                     "projects": projects, "godot_asset_handoff": "ASSET HANDOFF PASS",
                                     "truncated_png_rejected": True, "triangle_budget_rejected": True})
    evidence["identical_runs"] = evidence["runs"][0] == evidence["runs"][1]
    print(json.dumps(evidence, indent=2, sort_keys=True))
    if not evidence["identical_runs"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
