"""Opt-in test-only Godot 4.8 Linux persistence and delivery diagnostics."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

from reproduce_godot_closure import ROOT, PRESET, env_for, extract_result, host, run, sha

PROBE = r'''
extends SceneTree

var folder: String

func _initialize():
    call_deferred("check")

func path(name: String) -> String:
    return folder.path_join(name)

func state() -> Dictionary:
    return {"version": 1, "x": current_scene.player.x,
        "y": current_scene.player.y, "won": current_scene.won}

func write_text(name: String, contents: String) -> bool:
    var f := FileAccess.open(path(name), FileAccess.WRITE)
    if f == null:
        return false
    f.store_string(contents)
    f.flush()
    var ok := f.get_error() == OK
    f.close()
    return ok

func read_state(name: String) -> Variant:
    if not FileAccess.file_exists(path(name)):
        return null
    var f := FileAccess.open(path(name), FileAccess.READ)
    if f == null:
        return null
    if f.get_length() > 1024:
        f.close()
        return null
    var parsed := JSON.new()
    var err := parsed.parse(f.get_as_text())
    f.close()
    if err != OK or typeof(parsed.data) != TYPE_DICTIONARY:
        return null
    var d: Dictionary = parsed.data
    if d.size() != 4:
        return null
    for k in ["version", "x", "y", "won"]:
        if not d.has(k):
            return null
    for k in ["version", "x", "y"]:
        if typeof(d[k]) != TYPE_FLOAT and typeof(d[k]) != TYPE_INT:
            return null
        if not is_finite(float(d[k])):
            return null
    if d.version != 1 or typeof(d.won) != TYPE_BOOL:
        return null
    if d.x < 20 or d.x > 940 or d.y < 20 or d.y > 520:
        return null
    if d.won != (Vector2(d.x, d.y).distance_to(current_scene.goal) < 32.0):
        return null
    return d

func restore() -> Dictionary:
    for name in ["primary.json", "backup.json"]:
        var d: Variant = read_state(name)
        if d != null:
            current_scene.player = Vector2(d.x, d.y)
            current_scene.won = d.won
            return {"source": name, "state": state()}
    current_scene.player = Vector2(100, 270)
    current_scene.won = false
    return {"source": "initial", "state": state()}

func fail(msg: String):
    printerr("RECOVERY_ERROR: " + msg)
    quit(1)

func check():
    var args := OS.get_cmdline_user_args()
    folder = args[0]
    var action := args[1]
    change_scene_to_file("res://main.tscn")
    await scene_changed
    if action == "save":
        current_scene.move_player(Vector2.RIGHT, 240.0 / 240.0)
        if not write_text("backup.json", JSON.stringify(state())):
            fail("backup write")
            return
        current_scene.move_player(Vector2.RIGHT, 430.0 / 240.0)
        if not current_scene.won or not write_text("primary.tmp", JSON.stringify(state())):
            fail("primary staging")
            return
        if DirAccess.rename_absolute(path("primary.tmp"), path("primary.json")) != OK:
            fail("primary commit")
            return
        print("RECOVERY:" + JSON.stringify(state()))
    elif action == "load":
        var restored := restore()
        current_scene.move_player(Vector2.LEFT, 0.5)
        print("RECOVERY:" + JSON.stringify({"restored":restored,"continued":state()}))
    elif action == "interrupt":
        var restored := restore()
        if restored.source != "primary.json":
            fail("expected primary")
            return
        current_scene.move_player(Vector2.LEFT, 0.5)
        if not write_text("primary.tmp", JSON.stringify(state())):
            fail("staging")
            return
        if args[2] == "after":
            if DirAccess.rename_absolute(path("primary.tmp"),path("primary.json")) != OK:
                fail("commit")
                return
        if not write_text("ready.json", JSON.stringify(state())):
            fail("marker")
            return
        while true:
            await process_frame
    elif action == "malformed":
        var results := []
        var good_backup := FileAccess.get_file_as_string(path("backup.json"))
        for entry in [
            ["truncated", "{", true],
            ["unknown_schema", '{"version":2,"x":770,"y":270,"won":true}', true],
            ["out_of_bounds", '{"version":1,"x":9999,"y":270,"won":false}', true],
            ["wrong_type", '{"version":1,"x":"770","y":270,"won":true}', true],
            ["inconsistent_goal", '{"version":1,"x":770,"y":270,"won":false}', true],
            ["extra_field", '{"version":1,"x":770,"y":270,"won":true,"script":"bad"}', true],
            ["oversized", "x".repeat(1025), true],
            ["missing_primary", "", false],
        ]:
            if entry[2]:
                if not write_text("primary.json", entry[1]):
                    fail("malformed fixture write")
                    return
            elif FileAccess.file_exists(path("primary.json")):
                if DirAccess.remove_absolute(path("primary.json")) != OK:
                    fail("remove primary")
                    return
            var result := restore()
            var unchanged: bool = (FileAccess.get_file_as_string(path("primary.json")) == entry[1]
                if entry[2] else not FileAccess.file_exists(path("primary.json")))
            results.append({"case":entry[0],"result":result,"input_unchanged":unchanged,
                "backup_unchanged":FileAccess.get_file_as_string(path("backup.json")) == good_backup})
        if not write_text("primary.json","{") or not write_text("backup.json","[]"):
            fail("invalid pair fixture")
            return
        var fallback := restore()
        results.append({"case":"both_invalid","result":fallback,
            "input_unchanged":FileAccess.get_file_as_string(path("primary.json")) == "{",
            "backup_unchanged":FileAccess.get_file_as_string(path("backup.json")) == "[]"})
        print("RECOVERY:" + JSON.stringify(results))
    else:
        fail("unknown action")
        return
    quit(0)
'''


def execute(args, cwd, env, timeout=120):
    return subprocess.run([str(a) for a in args], cwd=cwd, env=env,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, timeout=timeout)


def package(godot, work, template, expected):
    work.mkdir()
    env = env_for(work)
    project = work / "project"
    run([sys.executable, ROOT/"pipelines/create_project.py", "--engine", "godot-2d",
         "--output", project], ROOT, env)
    sources = {p.relative_to(project).as_posix(): sha(p.read_bytes())
               for p in sorted(project.rglob("*")) if p.is_file()}
    preset = PRESET.replace("binary_format/embed_pck=false",
                            'binary_format/embed_pck=true\nbinary_format/architecture="x86_64"')
    (project/"export_presets.cfg").write_text(preset + f'custom_template/release="{template}"\n')
    output = work/"output"
    output.mkdir()
    exe = output/"game.x86_64"
    p = execute([godot,"--headless","--path",project,"--export-release","Linux",exe],work,env)
    if expected == "negative":
        assert p.returncode != 0 and 'Executable "pck" section not found' in p.stdout, p.stdout
        return {"exit":p.returncode,"error":'Executable "pck" section not found',
                "artifact_rejected":True}
    assert p.returncode == 0 and "ERROR:" not in p.stdout, p.stdout
    assert list(output.iterdir()) == [exe] and os.access(exe, os.X_OK)
    sections = run(["readelf","-SW",exe],work,env)
    match = re.search(r"\bpck\s+PROGBITS\s+[0-9a-f]+\s+([0-9a-f]+)\s+([0-9a-f]+)", sections)
    assert match, sections
    offset, length = (int(x,16) for x in match.groups())
    data = exe.read_bytes()
    assert offset > 0 and length > 0 and offset+length <= len(data) and data[offset:offset+4] == b"GDPC"
    isolated = work/"isolated"
    isolated.mkdir()
    shutil.move(exe,isolated/exe.name)
    # No source/project/PCK sidecar in launch cwd. No external Godot path invocation.
    launch_env = dict(env, PATH="/usr/bin:/bin")
    run([isolated/exe.name,"--headless","--","--smoke"],isolated,launch_env,"PLAYTEST PASS")
    assert list(isolated.iterdir()) == [isolated/exe.name]
    return {"source":sources,"export_exit":0,"bytes":len(data),"sha256":sha(data),
            "embedded_pck_offset":offset,"embedded_pck_bytes":length,
            "embedded_pck_sha256":sha(data[offset:offset+length]),
            "launch":"PLAYTEST PASS","sidecar_count":0}


def recovery(godot, work):
    work.mkdir()
    env = env_for(work)
    project = work/"project"
    run([sys.executable, ROOT/"pipelines/create_project.py","--engine","godot-2d","--output",project],ROOT,env)
    probe = project/"_diagnostic.gd"
    probe.write_text(PROBE)
    save = work/"save"
    save.mkdir()
    args = [godot,"--headless","--path",project,"--fixed-fps","60","--script",probe,"--",save]
    def invoke(action):
        return extract_result(run([*args,action],work,env,"RECOVERY:"),"RECOVERY:")
    init = {"version":1,"x":100,"y":270,"won":False}
    checkpoint = dict(init,x=340)
    goal = dict(init,x=770,won=True)
    continued = dict(init,x=650)
    saved = invoke("save")
    assert saved == goal
    restored = invoke("load")
    assert restored == {"restored":{"source":"primary.json","state":goal},"continued":continued}
    interrupts = []
    for stage, expected in [("before",goal),("after",continued)]:
        ready = save/"ready.json"
        primary = save/"primary.json"
        old = primary.read_bytes()
        with (work/"interrupt.log").open("w") as log:
            child = subprocess.Popen([str(a) for a in [*args,"interrupt",stage]],cwd=work,env=env,
                                     stdout=log,stderr=subprocess.STDOUT)
            try:
                deadline = time.monotonic()+45
                while time.monotonic()<deadline and child.poll() is None:
                    try:
                        if json.loads(ready.read_text()) == continued:
                            break
                    except (OSError,ValueError):
                        pass
                    time.sleep(0.03)
                else:
                    raise RuntimeError("No ready marker: "+(work/"interrupt.log").read_text()[-3000:])
                assert child.poll() is None
                child.kill()
                code = child.wait(timeout=10)
                assert code < 0
            finally:
                if child.poll() is None:
                    child.kill()
                    child.wait(timeout=10)
        ready.unlink()
        same = primary.read_bytes() == old
        assert same == (stage == "before")
        assert (save/"primary.tmp").exists() == (stage == "before")
        loaded = invoke("load")
        assert loaded["restored"] == {"source":"primary.json","state":expected}
        interrupts.append({"stage":stage,"kill_exit":code,"prior_primary_unchanged":same,
                           "loaded":loaded,"staging_file_present":(save/"primary.tmp").exists()})
    malformed = invoke("malformed")
    assert len(malformed) == 9
    for row in malformed:
        fallback = {"source":"initial","state":init} if row["case"]=="both_invalid" else {"source":"backup.json","state":checkpoint}
        assert row["result"] == fallback and row["input_unchanged"] and row["backup_unchanged"]
    return {"saved":saved,"restored":restored,"interruptions":interrupts,"malformed":malformed}


def main():
    godot = shutil.which("godot")
    if not godot or not shutil.which("objcopy") or not shutil.which("readelf"):
        raise SystemExit("Existing trusted Godot 4.8, objcopy and readelf required")
    version = subprocess.check_output([godot,"--version"],text=True).strip()
    assert version.startswith("4.8.") and host()["machine"] == "x86_64" and host()["system"] == "Linux"
    engine = Path(godot).resolve()
    evidence = {"baseline_commit":subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
                "godot":version,"engine_bytes":engine.stat().st_size,"engine_sha256":sha(engine.read_bytes()),
                "reproducer_sha256":sha(Path(__file__).read_bytes()),
                "helper_sha256":sha((ROOT/"tests/reproduce_godot_closure.py").read_bytes()),
                "host":host(),"physical_playtest":"NOT_RUN","official_release_template":"NOT_RUN",
                "official_template_reason":"Official matching Linux release template not available in this host; no download",
                "objcopy":subprocess.check_output(["objcopy","--version"],text=True).splitlines()[0]}
    with tempfile.TemporaryDirectory(prefix="gbd-delivery-") as temp:
        work = Path(temp)
        def build(i):
            branch = work/f"template{i}"
            branch.mkdir()
            section = branch/"pck"
            section.write_bytes(bytes(8))
            template = branch/"template"
            run(["objcopy","--add-section",f"pck={section}",engine,template],branch,os.environ)
            template.chmod(0o755)
            assert subprocess.check_output([template,"--version"],text=True).strip() == version
            record = package(godot,work/f"package{i}",template,"success")
            record["custom_template_sha256"] = sha(template.read_bytes())
            return record
        # Independent directories and XDG roots; sequential editor runs bound memory.
        evidence["negative_export"] = package(godot,work/"negative",engine,"negative")
        evidence["packages"] = [build(i) for i in range(2)]
        evidence["recovery_runs"] = [recovery(godot,work/f"recovery{i}") for i in range(2)]
        assert evidence["packages"][0] == evidence["packages"][1]
        assert evidence["recovery_runs"][0] == evidence["recovery_runs"][1]
    print(json.dumps(evidence,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
