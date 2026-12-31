"""Opt-in Godot 4.8 qualification: raw PCK, engine events/restart, measured workloads."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import struct
import subprocess
import sys
import tempfile
import time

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
INPUT_PROBE = r'''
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

func pad(button: JoyButton, down: bool):
    var event := InputEventJoypadButton.new()
    event.device = 0
    event.button_index = button
    event.pressed = down
    Input.parse_input_event(event)
    Input.flush_buffered_events()

func axis(value: float):
    var event := InputEventJoypadMotion.new()
    event.device = 0
    event.axis = JOY_AXIS_LEFT_X
    event.axis_value = value
    Input.parse_input_event(event)
    Input.flush_buffered_events()

func frames(count: int):
    for i in range(count):
        await process_frame

func state() -> Array:
    return [snappedf(current_scene.player.x, 0.0001),
        snappedf(current_scene.player.y, 0.0001), current_scene.won]

func check():
    Input.use_accumulated_input = false
    change_scene_to_file("res://main.tscn")
    await scene_changed
    await process_frame
    var initial := state()
    key(KEY_F9, true)
    await frames(10)
    key(KEY_F9, false)
    var unrelated := state()
    key(KEY_RIGHT, true)
    await frames(20)
    var keyboard := state()
    key(KEY_LEFT, true)
    await frames(10)
    var conflict := state()
    key(KEY_RIGHT, false)
    key(KEY_LEFT, false)
    await frames(10)
    var released := state()
    pad(JOY_BUTTON_DPAD_RIGHT, true)
    await frames(20)
    var dpad := state()
    pad(JOY_BUTTON_DPAD_RIGHT, false)
    await frames(10)
    var pad_released := state()
    axis(0.05)
    await frames(10)
    var deadzone := state()
    axis(1.0)
    await frames(20)
    var analog := state()
    axis(0.0)
    await frames(10)
    var analog_released := state()
    key(KEY_RIGHT, true)
    var goal_ticks := 0
    while not current_scene.won and goal_ticks < 200:
        await process_frame
        goal_ticks += 1
    key(KEY_RIGHT, false)
    var goal := state()
    var args := OS.get_cmdline_user_args()
    if "--interrupt" in args:
        var f := FileAccess.open(args[args.find("--interrupt")+1], FileAccess.WRITE)
        f.store_string(JSON.stringify({"initial": initial, "goal": goal}))
        f.close()
        while true:
            await process_frame
    var reload_error := reload_current_scene()
    await scene_changed
    await process_frame
    var reloaded := state()
    print("INPUT_RECOVERY:" + JSON.stringify({"initial":initial, "unrelated":unrelated,
        "keyboard":keyboard, "conflict":conflict, "released":released, "dpad":dpad,
        "pad_released":pad_released, "deadzone":deadzone, "analog":analog,
        "analog_released":analog_released, "goal_ticks":goal_ticks, "goal":goal,
        "reload_error":reload_error, "reloaded":reloaded}))
    quit(0)
'''
BENCH_PROBE = r'''
extends SceneTree

func _initialize():
    call_deferred("check")

func check():
    var world := Node2D.new()
    root.add_child(world)
    for y in range(16):
        for x in range(16):
            var body := StaticBody2D.new()
            body.position = Vector2(20 + x*32, 20 + y*32)
            var collision := CollisionShape2D.new()
            var shape := RectangleShape2D.new()
            shape.size = Vector2(12,12)
            collision.shape = shape
            body.add_child(collision)
            world.add_child(body)
    var grid := AStarGrid2D.new()
    grid.region = Rect2i(0,0,40,40)
    grid.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_NEVER
    grid.update()
    var rng := RandomNumberGenerator.new()
    rng.seed = 20261231
    var obstacles := 0
    for y in range(1,39):
        for x in range(1,39):
            if rng.randf() < 0.20:
                grid.set_point_solid(Vector2i(x,y))
                obstacles += 1
    # Endpoints on clear outer boundary guarantee a path.
    var routes := []
    for i in range(32):
        routes.append([Vector2i(0,rng.randi_range(0,39)),Vector2i(39,rng.randi_range(0,39))])
    await physics_frame
    await physics_frame
    var space := world.get_world_2d().direct_space_state
    var workloads := []
    for count in [64,256]:
        var times := []
        var sample_hits := -1
        for sample in range(140):
            await physics_frame
            var hits := 0
            var start := Time.get_ticks_usec()
            for i in range(count):
                var row := i%16
                var y := 20 + row*32 + (0 if i%2==0 else 15)
                var query := PhysicsRayQueryParameters2D.create(Vector2(-20,y),Vector2(540,y))
                if not space.intersect_ray(query).is_empty():
                    hits += 1
            var elapsed := Time.get_ticks_usec()-start
            if hits != count/2:
                print("BENCH_FAIL ray count ",hits)
                quit(1)
                return
            sample_hits = hits
            if sample>=20:
                times.append(elapsed)
        workloads.append({"name":"physics_raycast_2d","queries":count,"samples_us":times,
            "hits_per_sample":sample_hits})
    for count in [8,32]:
        var times := []
        var points := -1
        for sample in range(140):
            await physics_frame
            var total := 0
            var start := Time.get_ticks_usec()
            for i in range(count):
                var path := grid.get_id_path(routes[i][0], routes[i][1])
                if path.is_empty() or path[0]!=routes[i][0] or path[-1]!=routes[i][1]:
                    print("BENCH_FAIL path")
                    quit(1)
                    return
                total += path.size()
            var elapsed := Time.get_ticks_usec()-start
            if points != -1 and points != total:
                print("BENCH_FAIL path drift")
                quit(1)
                return
            points = total
            if sample>=20:
                times.append(elapsed)
        workloads.append({"name":"astar_grid_2d","queries":count,"samples_us":times,
            "path_points_per_sample":points})
    print("BENCH_RESULT:" + JSON.stringify({"static_colliders":256,"grid":[40,40],
        "obstacles":obstacles,"seed":20261231,"warmup":20,"samples":120,"workloads":workloads}))
    quit(0)
'''


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run(args, cwd, env, marker=None):
    p = subprocess.run([str(x) for x in args], cwd=cwd, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, timeout=120)
    if p.returncode or "SCRIPT ERROR:" in p.stdout or (marker and marker not in p.stdout):
        raise RuntimeError(f"{args[0]} exit={p.returncode}: {p.stdout[-5000:]}")
    return p.stdout


def extract_result(text, marker):
    return json.loads(next(line.split(marker, 1)[1] for line in text.splitlines()
                           if marker in line))


def pack_entries(data):
    """Inspect only own unencrypted standalone Godot 4.8 PCK v4 outputs."""
    assert data[:4] == b"GDPC" and len(data) >= 40
    version, major, minor, patch, flags, base, directory = struct.unpack_from("<5I2Q", data, 4)
    assert (version, major, minor, flags) == (4, 4, 8, 2)
    assert 40 <= base <= directory < len(data)
    count, = struct.unpack_from("<I", data, directory)
    assert 0 < count < 10000
    pos = directory + 4
    entries = {}
    for _ in range(count):
        length, = struct.unpack_from("<I", data, pos)
        pos += 4
        assert 0 < length <= 4096 and pos + length + 36 <= len(data)
        path = data[pos:pos+length].rstrip(b"\0").decode("utf-8")
        pos += length
        offset, size, digest, entry_flags = struct.unpack_from("<QQ16sI", data, pos)
        pos += 36
        assert entry_flags == 0 and base + offset + size <= directory and path not in entries
        body = data[base+offset:base+offset+size]
        assert hashlib.md5(body).digest() == digest
        entries[path] = body
    return entries


def env_for(work):
    env = dict(os.environ)
    for variable in ("XDG_DATA_HOME", "XDG_CONFIG_HOME", "XDG_CACHE_HOME"):
        p = work / variable.lower()
        p.mkdir()
        env[variable] = str(p)
    return env


def export(godot, work, fixed):
    work.mkdir()
    env = env_for(work)
    project = work / "project"
    run([sys.executable, ROOT/"pipelines/create_project.py", "--engine", "godot-2d",
         "--output", project], ROOT, env)
    scene = project/"main.tscn"
    original = scene.read_text()
    assert original.count(" unique_id=1]") == 1
    if not fixed:
        # Reproduce the old unassigned-node control in disposable source only.
        scene.write_text(original.replace(" unique_id=1]", "]"))
    files = {p.relative_to(project).as_posix(): sha(p.read_bytes())
             for p in sorted(project.rglob("*")) if p.is_file()}
    (project/"export_presets.cfg").write_text(PRESET)
    run([godot,"--headless","--path",project,"--editor","--import","--quit"],work,env)
    pack = work/"game.pck"
    run([godot,"--headless","--path",project,"--export-pack","Linux",pack],work,env)
    empty = work/"empty"
    empty.mkdir()
    run([godot,"--headless","--main-pack",pack,"--","--smoke"],empty,env,"PLAYTEST PASS")
    data = pack.read_bytes()
    entries = pack_entries(data)
    return {"source":files,"pack_bytes":len(data),"pack_sha256":sha(data),
            "entry_sha256":{p:sha(b) for p,b in entries.items()},"smoke":"PLAYTEST PASS"}, data, entries, project, env


def input_checks(godot, work, project, env):
    probe = project/"_input_recovery_probe.gd"
    probe.write_text(INPUT_PROBE)
    args = [godot,"--headless","--path",project,"--fixed-fps","60","--script",probe]
    marker = work/"interrupt-state.json"
    log = work/"interrupt.log"
    with log.open("w") as f:
        child = subprocess.Popen([str(x) for x in [*args,"--","--interrupt",marker]],
                                 cwd=work,env=env,stdout=f,stderr=subprocess.STDOUT)
        try:
            deadline = time.monotonic()+30
            while not marker.exists() and child.poll() is None and time.monotonic()<deadline:
                time.sleep(0.02)
            # Read after complete JSON write; child remains alive until killed.
            for _ in range(100):
                try:
                    interrupted = json.loads(marker.read_text())
                    break
                except (OSError, ValueError):
                    time.sleep(0.01)
            else:
                raise RuntimeError("No valid interrupt marker: "+log.read_text()[-2000:])
            assert child.poll() is None and interrupted["goal"][2]
            child.kill()
            exit_code = child.wait(timeout=10)
            assert exit_code != 0
        finally:
            if child.poll() is None:
                child.kill()
                child.wait(timeout=10)
    result = extract_result(run(args,work,env,"INPUT_RECOVERY:"),"INPUT_RECOVERY:")
    assert result["initial"] == result["unrelated"] == result["reloaded"] == [100,270,False]
    assert result["keyboard"][0] > 100
    assert result["keyboard"] == result["conflict"] == result["released"]
    assert result["dpad"][0] > result["released"][0]
    assert result["dpad"] == result["pad_released"] == result["deadzone"]
    assert result["analog"][0] > result["deadzone"][0]
    assert result["analog"] == result["analog_released"]
    assert result["goal"][2] and result["reload_error"] == 0
    assert interrupted["initial"] == result["initial"] and interrupted["goal"] == result["goal"]
    result.update({"killed_after_goal":True,"interrupt_exit_nonzero":True,
                   "restart_initial_matches":True})
    return result


def benchmark(godot, work):
    work.mkdir()
    env = env_for(work)
    # Original test-only project, no packaged upstream assets or benchmark code.
    (work/"project.godot").write_text('config_version=5\n[application]\nconfig/name="GBD Diagnostic Benchmark"\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
    probe = work/"bench.gd"
    probe.write_text(BENCH_PROBE)
    out = run([godot,"--headless","--path",work,"--fixed-fps","60","--script",probe],
              work,env,"BENCH_RESULT:")
    result = extract_result(out,"BENCH_RESULT:")
    for w in result["workloads"]:
        samples = sorted(w["samples_us"])
        assert len(samples)==120 and min(samples)>=0 and sum(samples)>0
        # Nearest rank; record raw timings as well as derived batch metrics.
        w["p50_us"], w["p95_us"], w["p99_us"] = samples[59],samples[113],samples[118]
        w["min_us"],w["max_us"] = samples[0],samples[-1]
        w["queries_per_second"] = round(w["queries"]*len(samples)*1e6/sum(samples),1)
        assert w.get("hits_per_sample",w.get("path_points_per_sample",0))>0
    return result


def host():
    cpu = platform.processor()
    try:
        cpu = next(line.split(":",1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                   if line.startswith("model name"))
    except (OSError,StopIteration):
        pass
    extra={}
    for p in ("/sys/fs/cgroup/cpu.max","/sys/fs/cgroup/memory.max"):
        try:
            extra[Path(p).name]=Path(p).read_text().strip()
        except OSError:
            pass
    return {"system":platform.system(),"machine":platform.machine(),"cpu_model":cpu,
            "logical_cpus_visible":os.cpu_count(),"affinity_count":len(os.sched_getaffinity(0)) if hasattr(os,"sched_getaffinity") else None,
            "cgroup":extra,"display_present":bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")),
            "dev_input_present":Path("/dev/input").exists()}


def main():
    godot=shutil.which("godot")
    if not godot:
        raise SystemExit("Existing trusted Godot editor required")
    version=subprocess.check_output([godot,"--version"],text=True).strip()
    assert version.startswith("4.8."), "PCK parser and scene ID qualification scoped to Godot 4.8"
    evidence={"baseline_commit":subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
              "reproducer_sha256":sha(Path(__file__).read_bytes()),"godot":version,"python":sys.version.split()[0],
              "host":host(),"unassigned_runs":[],"fixed_runs":[],"input_runs":[],"benchmark_runs":[]}
    with tempfile.TemporaryDirectory(prefix="gbd-closure-") as temp:
        work=Path(temp)
        controls=[];fixed=[]
        for i in range(2):
            controls.append(export(godot,work/f"unassigned{i}",False))
            fixed.append(export(godot,work/f"fixed{i}",True))
        for result in controls:evidence["unassigned_runs"].append(result[0])
        for result in fixed:evidence["fixed_runs"].append(result[0])
        a,b=controls
        assert a[0]["source"]==b[0]["source"] and a[1]!=b[1] and a[2].keys()==b[2].keys()
        drift=[p for p in a[2] if a[2][p]!=b[2][p]]
        assert len(drift)==1 and drift[0].endswith("-main.scn")
        u,v=a[2][drift[0]],b[2][drift[0]]
        # One PackedScene node_ids array with a single little-endian int32 ID.
        needle=b"node_ids\0"
        assert u.count(needle)==v.count(needle)==1
        pos=u.index(needle)+len(needle)+8
        assert len(u)==len(v) and u[:pos]==v[:pos] and u[pos+4:]==v[pos+4:]
        evidence["root_cause"]={"entry":drift[0],"field":"node_ids","entry_byte_offset":pos,
                    "unassigned_ids":[struct.unpack_from("<i",o,pos)[0] for o in (u,v)],
                    "changed_entry_bytes":sum(x!=y for x,y in zip(u,v)),
                    "changed_pack_bytes":sum(x!=y for x,y in zip(a[1],b[1]))}
        x,y=fixed
        assert x[0]==y[0] and x[1]==y[1] and x[2]==y[2]
        assert set(a[0]["source"])==set(x[0]["source"])
        assert [p for p in a[0]["source"] if a[0]["source"][p]!=x[0]["source"][p]]==["main.tscn"]
        assert set(a[2])==set(x[2]) and [p for p in a[2] if a[2][p]!=x[2][p]]==drift
        assert struct.unpack_from("<i",x[2][drift[0]],pos)[0]==1
        evidence["fixed_pack_identical"]=True
        evidence["stable_node_id"]=1
        for i, item in enumerate(fixed):
            evidence["input_runs"].append(input_checks(godot,work/f"fixed{i}",item[3],item[4]))
        assert evidence["input_runs"][0]==evidence["input_runs"][1]
        for i in range(3):
            evidence["benchmark_runs"].append(benchmark(godot,work/f"benchmark{i}"))
        first=evidence["benchmark_runs"][0]
        for run_data in evidence["benchmark_runs"][1:]:
            assert all(first[k]==run_data[k] for k in ("static_colliders","grid","obstacles","seed","warmup","samples"))
            for a,b in zip(first["workloads"],run_data["workloads"]):
                assert all(a.get(k)==b.get(k) for k in ("name","queries","hits_per_sample","path_points_per_sample"))
    print(json.dumps(evidence,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
