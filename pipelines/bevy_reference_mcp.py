#!/usr/bin/env python3
"""Read-only stdio MCP for an explicitly selected Bevy examples directory.

No package installation, engine execution, network listener, or arbitrary file access.
"""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import sys

MAX_FILES = 2000
MAX_BYTES = 128 * 1024
MAX_FRAME = 64 * 1024
TOOLS = [
    {"name": "list_bevy_examples", "description": "List Rust examples under the selected directory.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "read_bevy_example", "description": "Read one listed Rust example by relative path.",
     "inputSchema": {"type": "object", "properties": {"path": {"type": "string"}},
                     "required": ["path"], "additionalProperties": False}},
]


class Examples:
    def __init__(self, root):
        self.root = Path(root).resolve(strict=True)
        if not self.root.is_dir() or self.root.name != "examples":
            raise ValueError("Select a specific Bevy examples directory")

    def list(self):
        files = []
        for folder, dirs, names in os.walk(self.root, followlinks=False):
            dirs[:] = sorted(d for d in dirs if not (Path(folder) / d).is_symlink())
            for name in sorted(names):
                path = Path(folder) / name
                if path.suffix == ".rs" and not path.is_symlink() and path.is_file():
                    files.append(path.relative_to(self.root).as_posix())
                    if len(files) > MAX_FILES:
                        raise ValueError("Example count exceeds limit")
        return sorted(files)

    def read(self, name):
        if not isinstance(name, str) or not name or len(name) > 512 or "\\" in name or ":" in name:
            raise ValueError("Invalid relative example path")
        parts = name.split("/")
        path = PurePosixPath(name)
        if any(p in ("", ".", "..") for p in parts) or path.suffix != ".rs":
            raise ValueError("Only relative Rust example paths are allowed")
        current = self.root
        for part in parts:
            current = current / part
            if current.is_symlink():
                raise ValueError("Symbolic links are not allowed")
        if not current.resolve(strict=True).is_relative_to(self.root) or not current.is_file():
            raise ValueError("Example is outside the directory or not a file")
        # Trusted, practically immutable checkout required; this is not an OS sandbox.
        with current.open("rb") as stream:
            data = stream.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("Example exceeds size limit")
        return data.decode("utf-8")


def result_text(value, error=False):
    return {"content": [{"type": "text", "text": value}], "isError": error}


def dispatch(request, examples):
    if not isinstance(request, dict) or request.get("jsonrpc") != "2.0":
        return {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid request"}}
    if "id" not in request:
        return None
    response = {"jsonrpc": "2.0", "id": request["id"]}
    method = request.get("method")
    if method == "initialize":
        response["result"] = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
                              "serverInfo": {"name": "gbd-bevy-reference", "version": "0.1.0"}}
    elif method == "ping":
        response["result"] = {}
    elif method == "tools/list":
        response["result"] = {"tools": TOOLS}
    elif method == "tools/call":
        try:
            params = request.get("params", {})
            if not isinstance(params, dict):
                raise ValueError("Invalid tool params")
            name, args = params.get("name"), params.get("arguments", {})
            if name == "list_bevy_examples" and args == {}:
                value = json.dumps(examples.list())
            elif name == "read_bevy_example" and isinstance(args, dict) and set(args) == {"path"}:
                value = examples.read(args["path"])
            else:
                raise ValueError("Unknown tool or invalid arguments")
            response["result"] = result_text(value)
        except (OSError, ValueError) as exc:
            response["result"] = result_text(str(exc), True)
    else:
        response["error"] = {"code": -32601, "message": "Method not found"}
    return response


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--examples", required=True, type=Path)
    args = parser.parse_args()
    examples = Examples(args.examples)
    while True:
        line = sys.stdin.buffer.readline(MAX_FRAME + 1)
        if not line:
            break
        if len(line) > MAX_FRAME:
            return 1  # Never interpret the remainder of an oversized frame.
        try:
            response = dispatch(json.loads(line), examples)
        except (ValueError, RecursionError):
            response = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Invalid JSON"}}
        if response is not None:
            print(json.dumps(response), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
