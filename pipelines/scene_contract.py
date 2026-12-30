"""GBD Scene v1: bounded, portable primitive scene; no paths or executable content."""
import json
import re
from copy import deepcopy

VERSION = 1
MAX_ENTITIES = 16
KINDS = ("cube", "sphere")
IDENTIFIER = re.compile(r"[a-z][a-z0-9_]{0,31}\Z")


def identifier(value):
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ValueError("Invalid entity ID")
    return value


def vector(value, lo, hi):
    if not isinstance(value, list) or len(value) != 3 or any(type(x) is not int or not lo <= x <= hi for x in value):
        raise ValueError("Invalid bounded integer vector")
    return list(value)


def entity(value):
    if not isinstance(value, dict) or set(value) != {"id", "kind", "position_mm", "scale_milli"}:
        raise ValueError("Invalid entity fields")
    if value["kind"] not in KINDS:
        raise ValueError("Unsupported primitive")
    return {"id": identifier(value["id"]), "kind": value["kind"],
            "position_mm": vector(value["position_mm"], -100000, 100000),
            "scale_milli": vector(value["scale_milli"], 1, 10000)}


def snapshot(value):
    if not isinstance(value, dict) or set(value) != {"version", "entities"} or type(value["version"]) is not int or value["version"] != VERSION:
        raise ValueError("Invalid scene version or shape")
    items = value["entities"]
    if not isinstance(items, list) or len(items) > MAX_ENTITIES:
        raise ValueError("Scene entity limit exceeded")
    rows = [entity(x) for x in items]
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate entity ID")
    return {"version": VERSION, "entities": sorted(rows, key=lambda r: r["id"])}


def command(name, args):
    if not isinstance(args, dict):
        raise ValueError("Invalid scene arguments")
    if name == "scene_list" and args == {}:
        return ["scene_list"]
    if name == "scene_spawn":
        e = entity(args)
        return ["scene_spawn", e["id"], e["kind"], *map(str, e["position_mm"] + e["scale_milli"])]
    if name == "scene_transform" and set(args) == {"id", "position_mm", "scale_milli"}:
        return ["scene_transform", identifier(args["id"]), *map(str, vector(args["position_mm"],-100000,100000) + vector(args["scale_milli"],1,10000))]
    if name == "scene_delete" and set(args) == {"id"}:
        return ["scene_delete", identifier(args["id"])]
    raise ValueError("Unknown scene tool or invalid arguments")


class Plan:
    """Offline native authoring plan; never claims a live scene mutation."""
    def __init__(self):
        self.items = {}

    def call(self, name, args):
        command(name, args)
        if name == "scene_spawn":
            row = entity(args)
            if row["id"] in self.items or len(self.items) >= MAX_ENTITIES:
                raise ValueError("Duplicate entity or scene at capacity")
            self.items[row["id"]] = row
        elif name == "scene_transform":
            if args["id"] not in self.items:
                raise ValueError("Entity not found")
            self.items[args["id"]] = entity({**self.items[args["id"]], **args})
        elif name == "scene_delete":
            if args["id"] not in self.items:
                raise ValueError("Entity not found")
            del self.items[args["id"]]
        return snapshot({"version": VERSION, "entities": deepcopy(list(self.items.values()))})


def encode(value):
    return json.dumps(snapshot(value), indent=2) + "\n"
