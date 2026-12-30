"""Original Unreal editor commandlet importer for a fresh GBD scene project."""
import json
from pathlib import Path
import re
import unreal

MAP = "/Game/Maps/GBDPortableScene"


def vector(value, lo, hi):
    return isinstance(value, list) and len(value) == 3 and all(type(v) is int and lo <= v <= hi for v in value)


def load_plan(path):
    with path.open("rb") as stream:
        raw = stream.read(16385)
    if len(raw) > 16384:
        raise ValueError("Scene plan too large")
    plan = json.loads(raw)
    if (not isinstance(plan, dict) or set(plan) != {"version","entities"}
            or type(plan["version"]) is not int or plan["version"] != 1
            or not isinstance(plan["entities"],list) or len(plan["entities"]) > 16):
        raise ValueError("Invalid scene")
    ids = set()
    for item in plan["entities"]:
        if (not isinstance(item,dict) or set(item) != {"id","kind","position_mm","scale_milli"}
                or not isinstance(item["id"],str) or not re.fullmatch(r"[a-z][a-z0-9_]{0,31}",item["id"])
                or item["id"] in ids or item["kind"] not in ("cube","sphere")
                or not vector(item["position_mm"],-100000,100000) or not vector(item["scale_milli"],1,10000)):
            raise ValueError("Invalid entity")
        ids.add(item["id"])
    return plan


def main():
    plan = load_plan(Path(unreal.Paths.project_dir()) / "gbd-scene.json")
    if unreal.EditorAssetLibrary.does_asset_exist(MAP):
        raise RuntimeError("Portable level already exists")
    meshes = {k: unreal.load_asset("/Engine/BasicShapes/" + name) for k,name in (("cube","Cube"),("sphere","Sphere"))}
    if not all(meshes.values()):
        raise RuntimeError("Engine primitive meshes unavailable")
    unreal.EditorAssetLibrary.make_directory("/Game/Maps")
    levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if not levels.new_level(MAP):
        raise RuntimeError("Could not create new level")
    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    for item in plan["entities"]:
        x,y,z = item["position_mm"]
        sx,sy,sz = item["scale_milli"]
        # Canonical right/up/forward -> Unreal forward/right/up; mm -> cm.
        actor = actors.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(z/10,x/10,y/10))
        if not actor:
            raise RuntimeError("Actor creation failed")
        actor.set_actor_label(item["id"])
        component = actor.static_mesh_component
        if not component.set_static_mesh(meshes[item["kind"]]):
            raise RuntimeError("Mesh assignment failed")
        actor.set_actor_scale3d(unreal.Vector(sz/1000,sx/1000,sy/1000))
    if not levels.save_current_level() or not unreal.EditorAssetLibrary.does_asset_exist(MAP):
        raise RuntimeError("Level save failed")
    unreal.log("GBD_PORTABLE_SCENE_PASS")


if __name__ == "__main__":
    main()
