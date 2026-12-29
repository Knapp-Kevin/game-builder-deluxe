#!/usr/bin/env python3
"""Deterministic PNG-header and GLB-v2 triangle-budget validation, not visual QA."""
import argparse
import json
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\\x89PNG\\r\\n\\x1a\\n"
GLB_MAGIC = b"glTF"

def validate_png(path, max_dimension, require_alpha):
    with path.open("rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_MAGIC or header[12:16] != b"IHDR":
        raise ValueError("invalid PNG header")
    width, height, depth, color, *_ = struct.unpack(">IIBBBBB", header[16:29])
    if not (1 <= width <= max_dimension and 1 <= height <= max_dimension):
        raise ValueError(f"out-of-range dimensions {width}x{height}")
    if require_alpha and color not in (4, 6):
        raise ValueError("PNG has no explicit alpha channel")
    return {"width": width, "height": height, "bit_depth": depth, "color_type": color}

def validate_glb(path, max_triangles):
    with path.open("rb") as handle:
        head = handle.read(12)
        if len(head) != 12:
            raise ValueError("truncated GLB")
        magic, version, declared_size = struct.unpack("<4sII", head)
        if magic != GLB_MAGIC or version != 2 or declared_size != path.stat().st_size:
            raise ValueError("invalid GLB header/size/version")
        chunk_header = handle.read(8)
        if len(chunk_header) != 8:
            raise ValueError("missing JSON chunk")
        json_len, chunk_type = struct.unpack("<I4s", chunk_header)
        if chunk_type != b"JSON" or json_len + 20 > declared_size:
            raise ValueError("invalid JSON chunk")
        document = json.loads(handle.read(json_len))
    if document.get("asset", {}).get("version") != "2.0":
        raise ValueError("unsupported glTF version")
    meshes, accessors = document.get("meshes", []), document.get("accessors", [])
    if not meshes:
        raise ValueError("no meshes")
    triangles = 0
    for mesh in meshes:
        for primitive in mesh.get("primitives", []):
            if primitive.get("mode", 4) != 4:
                raise ValueError("only triangle-list primitives supported")
            index = primitive.get("indices", primitive.get("attributes", {}).get("POSITION"))
            if not isinstance(index, int) or not 0 <= index < len(accessors):
                raise ValueError("invalid or missing position/index accessor")
            count = accessors[index].get("count")
            if not isinstance(count, int) or count < 3 or count % 3:
                raise ValueError("invalid triangle count")
            triangles += count // 3
    if triangles > max_triangles:
        raise ValueError(f"triangle limit exceeded: {triangles} > {max_triangles}")
    return {"meshes": len(meshes), "triangles": triangles}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--max-dimension", type=int, default=4096)
    parser.add_argument("--max-triangles", type=int, default=100000)
    parser.add_argument("--require-alpha", action="store_true")
    args = parser.parse_args()
    files = [args.path] if args.path.is_file() else sorted(p for p in args.path.rglob("*") if p.suffix.lower() in (".png", ".glb")) if args.path.is_dir() else []
    if not files:
        print("FAIL: no PNG/GLB assets to validate", file=sys.stderr)
        return 2
    results, failed = [], False
    for file in files:
        try:
            if file.suffix.lower() == ".png":
                result = validate_png(file, args.max_dimension, args.require_alpha)
            elif file.suffix.lower() == ".glb":
                result = validate_glb(file, args.max_triangles)
            else:
                raise ValueError("unsupported asset type")
            results.append({"path": str(file), "ok": True, "metrics": result})
        except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
            failed = True
            results.append({"path": str(file), "ok": False, "error": str(exc)})
    print(json.dumps(results, indent=2))
    return int(failed)

if __name__ == "__main__":
    raise SystemExit(main())
