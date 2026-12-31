"""Opt-in qualification of an existing starter; no installation or new runtime binding."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PRESET = """[preset.0]
name="Linux"
platform="Linux"
runnable=true
advanced_options=false
dedicated_server=false
custom_features=""
export_filter="all_resources"
include_filter=""
exclude_filter=""
export_path=""
script_export_mode=1
[preset.0.options]
binary_format/embed_pck=false
"""
PROBE = r'''
extends SceneTree

func _initialize():
    call_deferred("check")

func key(code: Key, down: bool):
    var event := InputEventKey.new()
    event.keycode = code
    event.physical_keycode = code
    event.pressed = down
    Input.parse_input_event(event)
    Input.flush_buffered_events()

func check():
    Input.use_accumulated_input = false
    var scene = load("res://main.tscn").instantiate()
    root.add_child(scene)
    await process_frame
    var trace = []
    for tick in range(200):
        if tick == 2:
            key(KEY_F9, true)
        if tick == 3:
            key(KEY_F9, false)
        if tick == 10:
            key(KEY_RIGHT, true)
        if "--changed" in OS.get_cmdline_user_args():
            if tick == 100:
                key(KEY_RIGHT, false)
                key(KEY_LEFT, true)
            if tick == 101:
                key(KEY_LEFT, false)
                key(KEY_RIGHT, true)
        if tick == 177:
            key(KEY_RIGHT, false)
        await process_frame
        trace.append([tick, snappedf(scene.player.x, 0.0001),
            snappedf(scene.player.y, 0.0001), scene.won,
            Input.is_action_pressed("ui_right"), Input.is_action_pressed("ui_left")])
    print("ENGINE_INPUT_TRACE:" + JSON.stringify(trace))
    quit(0)
'''


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run(args, cwd, env, marker=None):
    result = subprocess.run([str(x) for x in args], cwd=cwd, env=env,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, timeout=120)
    if result.returncode or (marker and marker not in result.stdout):
        raise RuntimeError(f"{args[0]} exit={result.returncode}: {result.stdout[-5000:]}")
    return result.stdout


def main():
    godot = shutil.which("godot")
    if not godot:
        raise SystemExit("Existing trusted Godot editor required")
    evidence = {"source_commit": subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "reproducer_sha256": sha(Path(__file__).read_bytes()),
        "godot": subprocess.check_output([godot, "--version"], text=True).strip(),
        "python": sys.version.split()[0], "runs": []}
    with tempfile.TemporaryDirectory(prefix="gbd-north-star-") as temporary:
        for i in range(2):
            work = Path(temporary) / str(i)
            work.mkdir()
            project = work / "project"
            env = dict(os.environ)
            for variable in ("XDG_DATA_HOME", "XDG_CONFIG_HOME", "XDG_CACHE_HOME"):
                path = work / variable.lower()
                path.mkdir()
                env[variable] = str(path)
            run([sys.executable, ROOT / "pipelines/create_project.py", "--engine",
                 "godot-2d", "--output", project], ROOT, env)
            starter = {p.relative_to(project).as_posix(): sha(p.read_bytes())
                       for p in sorted(project.rglob("*")) if p.is_file()}
            (project / "export_presets.cfg").write_text(PRESET)
            # Use the installed editor's built-in pack export; no export templates,
            # downloads, platform binary, upstream scripts, or project code changes.
            run([godot, "--headless", "--path", project, "--editor", "--import", "--quit"],
                work, env)
            pack = work / "game.pck"
            run([godot, "--headless", "--path", project, "--export-pack", "Linux", pack],
                work, env)
            assert pack.is_file() and pack.stat().st_size > 0
            empty = work / "empty"
            empty.mkdir()
            run([godot, "--headless", "--main-pack", pack, "--", "--smoke"],
                empty, env, "PLAYTEST PASS")
            assert not any(empty.rglob("project.godot"))
            # Write diagnostic script after export, not into the shipped pack.
            probe = project / "_qualification_probe.gd"
            probe.write_text(PROBE)
            def trace(changed=False):
                args = [godot, "--headless", "--path", project, "--fixed-fps", "60",
                        "--script", probe]
                if changed:
                    args += ["--", "--changed"]
                out = run(args, work, env, "ENGINE_INPUT_TRACE:")
                return json.loads(next(line.split("ENGINE_INPUT_TRACE:", 1)[1]
                    for line in out.splitlines() if "ENGINE_INPUT_TRACE:" in line))
            original, altered = trace(), trace(True)
            assert len(original) == len(altered) == 200
            assert all(row[1:3] == [100, 270] and not row[3] for row in original[:10])
            assert all(row[4] and not row[5] for row in original[10:177])
            assert original[10][1] > 100
            assert any(row[3] for row in original)
            assert all(row[1:4] == original[177][1:4] and not row[4] and not row[5]
                       for row in original[177:])
            assert original[:100] == altered[:100] and original[100] != altered[100]
            assert altered[100][5] and not altered[100][4] and altered[100][1] < altered[99][1]
            evidence["runs"].append({"starter_files": starter, "pack_bytes": pack.stat().st_size,
                "pack_sha256": sha(pack.read_bytes()), "pack_smoke": "PLAYTEST PASS",
                "input_ticks": len(original), "input_trace_sha256": sha(json.dumps(original,
                    separators=(",", ":")).encode()), "changed_trace_sha256": sha(json.dumps(altered,
                    separators=(",", ":")).encode()), "first_changed_tick": 100,
                "first_goal_tick": next(row[0] for row in original if row[3]),
                "released_x": original[177][1], "neutral_ticks": 10, "released_ticks": 23})
    a, b = evidence["runs"]
    evidence["input_identical"] = all(a[key] == b[key] for key in a
                                     if key not in {"pack_sha256", "pack_bytes"})
    evidence["pack_identical"] = a["pack_sha256"] == b["pack_sha256"]
    print(json.dumps(evidence, indent=2, sort_keys=True))
    if not evidence["input_identical"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
