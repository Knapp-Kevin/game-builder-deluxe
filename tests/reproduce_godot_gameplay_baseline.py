"""Opt-in original headless arena workload on the unchanged Godot 2D starter."""
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

from reproduce_godot_closure import ROOT, env_for, extract_result, host, run, sha

PROBE = r'''
extends SceneTree

const DT := 1.0 / 60.0
const WARMUP := 60
const SAMPLES := 360
const CELL := 32
const REPATH := 24

func _initialize():
    call_deferred("check")

func cell_of(p: Vector2) -> Vector2i:
    return Vector2i(int(p.x / CELL), int(p.y / CELL))

func check():
    var count := int(OS.get_cmdline_user_args()[0])
    if count != 32 and count != 128:
        quit(2)
        return
    change_scene_to_file("res://main.tscn")
    await scene_changed
    # Drive the original movement rule at explicit fixed physics ticks.
    # Keep the original scene and its source unchanged; disable its default process.
    current_scene.set_process(false)
    var arena := Node2D.new()
    root.add_child(arena)
    var grid := AStarGrid2D.new()
    grid.region = Rect2i(0, 0, 30, 17)
    grid.cell_size = Vector2(CELL, CELL)
    grid.offset = Vector2(CELL / 2, CELL / 2)
    grid.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_NEVER
    grid.update()
    var obstacle_count := 0
    for y in [2,4,6,10,12,14]:
        for x in range(3, 28, 4):
            grid.set_point_solid(Vector2i(x,y))
            var body := StaticBody2D.new()
            body.position = grid.get_point_position(Vector2i(x,y))
            var shape := RectangleShape2D.new()
            shape.size = Vector2(30,30)
            var collision := CollisionShape2D.new()
            collision.shape = shape
            body.add_child(collision)
            arena.add_child(body)
            obstacle_count += 1
    var rng := RandomNumberGenerator.new()
    rng.seed = 20261231
    var agents: Array[Node2D] = []
    var paths: Array[PackedVector2Array] = []
    var next_points: Array[int] = []
    for i in range(count):
        var cell := Vector2i(rng.randi_range(1,28),rng.randi_range(1,15))
        while grid.is_point_solid(cell):
            cell = Vector2i(rng.randi_range(1,28),rng.randi_range(1,15))
        var actor := Node2D.new()
        arena.add_child(actor)
        actor.position = grid.get_point_position(cell)
        agents.append(actor)
        paths.append(PackedVector2Array())
        next_points.append(0)
    await physics_frame
    await physics_frame
    var space := arena.get_world_2d().direct_space_state
    var samples: Array[int] = []
    var wall_samples: Array[int] = []
    var rays := 0
    var blocked := 0
    var repaths := 0
    var moves := 0
    var path_points := 0
    var wins := 0
    var trace: Array = []
    var prior := Time.get_ticks_usec()
    for tick in range(WARMUP + SAMPLES):
        await physics_frame
        var start := Time.get_ticks_usec()
        var direction := Vector2.RIGHT if tick < 170 else (Vector2.LEFT if tick < 340 else Vector2.ZERO)
        current_scene.move_player(direction, DT)
        var target: Vector2 = current_scene.player
        current_scene.queue_redraw()
        var step_blocked := 0
        var step_repaths := 0
        var step_moves := 0
        var step_points := 0
        for i in range(count):
            var actor: Node2D = agents[i]
            if tick == 0 or (tick % REPATH) == (i % REPATH):
                var path := grid.get_point_path(cell_of(actor.position), cell_of(target))
                if path.is_empty() or cell_of(path[-1]) != cell_of(target):
                    printerr("ARENA_FAIL path ",i," tick ",tick)
                    quit(1)
                    return
                paths[i] = path
                next_points[i] = mini(1,path.size()-1)
                step_points += path.size()
                step_repaths += 1
            if next_points[i] < paths[i].size():
                var before := actor.position
                var waypoint := paths[i][next_points[i]]
                actor.position = before.move_toward(waypoint, 96.0 * DT)
                if actor.position != before:
                    step_moves += 1
                if actor.position == waypoint:
                    next_points[i] += 1
            var ray := PhysicsRayQueryParameters2D.create(actor.position, target)
            if not space.intersect_ray(ray).is_empty():
                step_blocked += 1
        var elapsed := Time.get_ticks_usec() - start
        if tick >= WARMUP:
            samples.append(elapsed)
            wall_samples.append(start - prior)
            rays += count
            blocked += step_blocked
            repaths += step_repaths
            moves += step_moves
            path_points += step_points
            wins += int(current_scene.won)
        prior = start
        # Trace the checkpointed original game state and all actor transforms.
        if tick % 30 == 0 or tick == WARMUP + SAMPLES - 1:
            var positions: Array = []
            for actor in agents:
                positions.append([snappedf(actor.position.x,0.001),snappedf(actor.position.y,0.001)])
            trace.append([tick,[target.x,target.y,current_scene.won],positions,step_blocked])
    var digest := JSON.stringify(trace).sha256_text()
    print("ARENA_RESULT:" + JSON.stringify({
        "agents":count,"obstacles":obstacle_count,"seed":20261231,"warmup_ticks":WARMUP,
        "measured_ticks":SAMPLES,"fixed_delta":DT,"repath_period":REPATH,"rays":rays,
        "blocked_rays":blocked,"repaths":repaths,"actor_moves":moves,"path_points":path_points,
        "goal_ticks":wins,"final_player":[current_scene.player.x,current_scene.player.y,current_scene.won],
        "trace_sha256":digest,"script_us":samples,"headless_frame_interval_us":wall_samples,
        "static_memory_bytes":OS.get_static_memory_usage(),
        "static_memory_peak_bytes":OS.get_static_memory_peak_usage()}))
    quit(0)
'''


def stats(samples):
    ordered = sorted(samples)
    assert len(ordered) == 360 and min(ordered) >= 0 and sum(ordered) > 0
    return {"p50_us": ordered[math.ceil(.50*len(ordered))-1],
            "p95_us": ordered[math.ceil(.95*len(ordered))-1],
            "p99_us": ordered[math.ceil(.99*len(ordered))-1],
            "max_us": ordered[-1], "min_us": ordered[0],
            "over_60hz_tick_budget":sum(x>1e6/60 for x in ordered)}


def trial(godot, work, agents):
    work.mkdir()
    env = env_for(work)
    project = work/"project"
    run([sys.executable,ROOT/"pipelines/create_project.py","--engine","godot-2d","--output",project],work,env)
    source = {p.relative_to(project).as_posix(): sha(p.read_bytes())
              for p in sorted(project.rglob("*")) if p.is_file()}
    probe = project/"_arena_diagnostic.gd"
    probe.write_text(PROBE)
    start = time.monotonic()
    out = run([godot,"--headless","--path",project,"--fixed-fps","60","--script",probe,"--",str(agents)],
              work,env,"ARENA_RESULT:")
    result = extract_result(out,"ARENA_RESULT:")
    assert result["agents"] == agents and result["obstacles"] == 42
    assert result["rays"] == agents*360 and result["repaths"] == agents*15
    assert 0 < result["blocked_rays"] < result["rays"] and 0 < result["actor_moves"] <= result["rays"]
    assert result["path_points"] > result["repaths"] and result["goal_ticks"] > 0
    assert result["final_player"] == [100,270,False]
    assert result["static_memory_peak_bytes"] >= result["static_memory_bytes"] >= 0
    result["source"] = source
    result["script_stats"] = stats(result["script_us"])
    result["headless_frame_interval_stats"] = stats(result["headless_frame_interval_us"])
    result["process_wall_seconds"] = round(time.monotonic()-start,4)
    return result


def main():
    godot = shutil.which("godot")
    if not godot:
        raise SystemExit("Existing trusted Godot 4.8 required")
    version = subprocess.check_output([godot,"--version"],text=True).strip()
    assert version.startswith("4.8.")
    evidence = {"baseline_commit":subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
                "godot":version,"engine_sha256":sha(Path(godot).resolve().read_bytes()),
                "reproducer_sha256":sha(Path(__file__).read_bytes()),
                "helper_sha256":sha((ROOT/"tests/reproduce_godot_closure.py").read_bytes()),
                "host":host(),"logical_tick_hz":60,"rendered_frame_time":"NOT_RUN",
                "physical_playtest":"NOT_RUN","target_hardware_budget":"NOT_ESTABLISHED",
                "runs":[]}
    stable = ("agents","obstacles","seed","warmup_ticks","measured_ticks","repath_period","rays",
              "blocked_rays","repaths","actor_moves","path_points","goal_ticks","final_player",
              "trace_sha256","source")
    with tempfile.TemporaryDirectory(prefix="gbd-arena-") as temp:
        for agents in (32,128):
            runs = [trial(godot,Path(temp)/f"arena-{agents}-{i}",agents) for i in range(3)]
            assert all({k:r[k] for k in stable}=={k:runs[0][k] for k in stable} for r in runs)
            evidence["runs"].append({"agents":agents,"repetitions":runs,"deterministic_counts_and_trace":True})
    print(json.dumps(evidence,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
