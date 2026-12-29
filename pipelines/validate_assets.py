#!/usr/bin/env python3
"""Deterministic PNG integrity and GLB-v2 triangle-budget validation, not visual QA."""
import argparse
import json
import struct
import sys
import zlib
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
GLB_MAGIC = b"glTF"

def validate_png(path, max_dimension, require_alpha):
    with path.open("rb") as handle:
        if handle.read(8) != PNG_MAGIC:
            raise ValueError("invalid PNG signature")
        data = bytearray()
        width = height = depth = color = None
        while True:
            header = handle.read(8)
            if len(header) != 8:
                raise ValueError("truncated PNG chunk")
            length, kind = struct.unpack(">I4s", header)
            if length > 64 * 1024 * 1024:
                raise ValueError("PNG chunk too large")
            payload, crc = handle.read(length), handle.read(4)
            if len(payload) != length or len(crc) != 4 or zlib.crc32(kind + payload) != struct.unpack(">I", crc)[0]:
                raise ValueError("invalid PNG chunk CRC or length")
            if width is None and kind != b"IHDR":
                raise ValueError("IHDR must be first")
            if kind == b"IHDR":
                if width is not None or length != 13:
                    raise ValueError("invalid IHDR")
                width, height, depth, color, compression, filtering, interlace = struct.unpack(">IIBBBBB", payload)
                if not (1 <= width <= max_dimension and 1 <= height <= max_dimension):
                    raise ValueError(f"out-of-range dimensions {width}x{height}")
                if depth != 8 or color not in (0, 2, 4, 6) or compression or filtering or interlace:
                    raise ValueError("only non-interlaced 8-bit grayscale/RGB/alpha PNG supported")
                if require_alpha and color not in (4, 6):
                    raise ValueError("PNG has no explicit alpha channel")
            elif kind == b"IDAT":
                data += payload
                if len(data) > 64 * 1024 * 1024:
                    raise ValueError("compressed PNG too large")
            elif kind == b"IEND":
                if length or handle.read(1):
                    raise ValueError("invalid IEND or trailing bytes")
                break
        stride = width * {0: 1, 2: 3, 4: 2, 6: 4}[color] + 1
        expected = stride * height
        if expected > 128 * 1024 * 1024:
            raise ValueError("decoded PNG exceeds memory budget")
        decoder = zlib.decompressobj()
        try:
            raw = decoder.decompress(bytes(data), expected + 1)
        except zlib.error as exc:
            raise ValueError("invalid PNG compressed stream") from exc
        if len(raw) != expected or not decoder.eof or decoder.unused_data or any(raw[i] > 4 for i in range(0, expected, stride)):
            raise ValueError("invalid decoded PNG scanlines")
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
        if json_len % 4:
            raise ValueError("unaligned JSON chunk")
        document = json.loads(handle.read(json_len))
        binary_size = 0
        if handle.tell() < declared_size:
            next_header = handle.read(8)
            if len(next_header) != 8:
                raise ValueError("truncated BIN chunk header")
            binary_size, chunk_kind = struct.unpack("<I4s", next_header)
            if chunk_kind != b"BIN\x00" or binary_size % 4 or handle.tell() + binary_size != declared_size:
                raise ValueError("invalid BIN chunk")
        for buffer in document.get("buffers", []):
            if "uri" in buffer or not 0 <= buffer.get("byteLength", -1) <= binary_size:
                raise ValueError("external or truncated GLB buffer")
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
            positions = primitive.get("attributes", {}).get("POSITION")
            if not isinstance(positions, int) or not 0 <= positions < len(accessors):
                raise ValueError("missing POSITION accessor")
            for accessor_index in {positions, index}:
                accessor = accessors[accessor_index]
                views = document.get("bufferViews", [])
                vi = accessor.get("bufferView")
                if not isinstance(vi, int) or not 0 <= vi < len(views):
                    raise ValueError("missing bufferView")
                view = views[vi]
                if view.get("buffer") != 0 or not 0 <= view.get("byteOffset", 0) <= binary_size or not 0 < view.get("byteLength", 0) <= binary_size - view.get("byteOffset", 0):
                    raise ValueError("invalid bufferView bounds")
                widths = {5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4}
                element_width = widths.get(accessor.get("componentType"), 0) * {"SCALAR": 1, "VEC3": 3}.get(accessor.get("type"), 0)
                n = accessor.get("count", 0)
                stride = view.get("byteStride", element_width)
                offset = accessor.get("byteOffset", 0)
                if not element_width or not isinstance(n, int) or n <= 0 or stride < element_width or offset < 0 or offset + (n - 1) * stride + element_width > view["byteLength"]:
                    raise ValueError("accessor exceeds bufferView")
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
        except (OSError, ValueError, KeyError, TypeError, struct.error) as exc:
            failed = True
            results.append({"path": str(file), "ok": False, "error": str(exc)})
    print(json.dumps(results, indent=2))
    return int(failed)

if __name__ == "__main__":
    raise SystemExit(main())
