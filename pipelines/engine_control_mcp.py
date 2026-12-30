#!/usr/bin/env python3
"""Original fixed-authority stdio MCP for Bevy ECS and disposable native qualification."""
import argparse
import json
import math
import queue
import subprocess
import sys
import threading
from pathlib import Path

if __package__:
    from .qualify_engine import explicit_tool, qualify, ROOT
else:
    from qualify_engine import explicit_tool, qualify, ROOT

MAX_FRAME = 65536
DIRECTIONS = ("left", "right", "up", "down")


def tool(name, description, properties=None):
    props = properties or {}
    return {"name": name, "description": description, "inputSchema": {
        "type": "object", "properties": props, "required": list(props),
        "additionalProperties": False}}


BEVY_TOOLS = [
    tool("bevy_state", "Read the state of this isolated headless Bevy ECS session."),
    tool("bevy_move", "Inject a directional key for 1–120 fixed 50 ms ECS ticks.", {
        "direction": {"type": "string", "enum": list(DIRECTIONS)},
        "ticks": {"type": "integer", "minimum": 1, "maximum": 120}}),
    tool("bevy_reset", "Reset the gameplay state in this isolated headless session.")
]
NATIVE_TOOLS = [
    tool("qualification_status", "Read target and one-shot qualification status."),
    tool("run_qualification", "Run the pre-authorized fixed native build and smoke in a new project; may take minutes.")
]


class Bevy:
    tools = BEVY_TOOLS

    def __init__(self, executable, timeout=5):
        self.timeout = timeout
        self.proc = subprocess.Popen([explicit_tool(executable)], stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.responses = queue.Queue(maxsize=1)
        self.stop = threading.Event()
        self.reader = threading.Thread(target=self._read, daemon=True)
        self.reader.start()

    def _read(self):
        while not self.stop.is_set():
            line = self.proc.stdout.readline(1025)
            try:
                self.responses.put_nowait(line)
            except queue.Full:
                self.stop.set()
                return
            if not line or len(line) > 1024:
                return

    def close(self):
        self.stop.set()
        if self.proc.poll() is None:
            self.proc.kill()
        self.proc.wait(timeout=5)
        self.reader.join(timeout=1)
        self.proc.stdin.close()
        self.proc.stdout.close()

    def call(self, name, args):
        if name == "bevy_state" and args == {}:
            cmd = "state"
        elif name == "bevy_reset" and args == {}:
            cmd = "reset"
        elif name == "bevy_move" and isinstance(args, dict) and set(args) == {"direction", "ticks"}:
            d, n = args["direction"], args["ticks"]
            if d not in DIRECTIONS or type(n) is not int or not 1 <= n <= 120:
                raise ValueError("Invalid direction or tick count")
            cmd = f"move {d} {n}"
        else:
            raise ValueError("Unknown tool or invalid arguments")
        if self.stop.is_set() or self.proc.poll() is not None:
            raise ValueError("Bevy worker unavailable; restart explicitly")
        try:
            self.proc.stdin.write((cmd + "\n").encode("ascii"))
            self.proc.stdin.flush()
            line = self.responses.get(timeout=self.timeout)
            state = json.loads(line)
            if len(line) > 1024 or not isinstance(state, dict) or set(state) != {"x", "y", "won"}:
                raise ValueError("Invalid worker state")
            for key, limit in (("x", 4), ("y", 2.5)):
                if type(state[key]) not in (int, float) or not math.isfinite(state[key]) or abs(state[key]) > limit:
                    raise ValueError("Invalid worker position")
            if type(state["won"]) is not bool:
                raise ValueError("Invalid worker goal state")
            return state
        except (OSError, ValueError, OverflowError, queue.Empty) as exc:
            self.close()
            raise ValueError("Bevy worker failed; no automatic replay or restart") from exc


class Native:
    tools = NATIVE_TOOLS

    def __init__(self, engine, executable, output, build_tool=None, timeout=900):
        if engine not in ("unity", "unreal"):
            raise ValueError("Unsupported native engine")
        self.engine = engine
        self.executable = explicit_tool(executable)
        self.build_tool = explicit_tool(build_tool) if build_tool else None
        if (engine == "unreal") != bool(self.build_tool):
            raise ValueError("Only Unreal requires a build tool")
        self.output = Path(output).absolute()
        if self.output.exists() or self.output.is_symlink() or self.output.resolve().is_relative_to(ROOT):
            raise ValueError("Qualification output must be new and outside the repository")
        if not self.output.parent.is_dir() or not 1 <= timeout <= 3600:
            raise ValueError("Invalid output parent or timeout")
        self.timeout = timeout
        self.state = "ready"

    def close(self):
        pass

    def call(self, name, args):
        if args != {}:
            raise ValueError("Native tools take no arguments")
        if name == "qualification_status":
            return {"engine": self.engine, "status": self.state}
        if name != "run_qualification" or self.state != "ready":
            raise ValueError("Unknown tool or qualification already attempted; no automatic retry")
        self.state = "failed"
        report = qualify(self.engine, self.output, self.executable, self.build_tool, self.timeout)
        self.state = report["status"]
        return {"engine": self.engine, "status": self.state,
                "stages": [{"name": s["name"], "status": s["status"]} for s in report["stages"]],
                "report": str(self.output / "qualification.json")}


def dispatch(request, backend):
    if not isinstance(request, dict) or request.get("jsonrpc") != "2.0" or not isinstance(request.get("method"), str):
        return {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid request"}}
    if "id" not in request:
        return None
    rid = request["id"]
    if type(rid) not in (int, str) and rid is not None:
        return {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid ID"}}
    response = {"jsonrpc": "2.0", "id": rid}
    method = request["method"]
    if method == "initialize":
        params = request.get("params", {})
        version = params.get("protocolVersion") if isinstance(params, dict) else None
        response["result"] = {"protocolVersion": version if version in ("2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25") else "2025-06-18",
                              "capabilities": {"tools": {}}, "serverInfo": {"name": "gbd-engine-control", "version": "0.1.0"}}
    elif method == "ping":
        response["result"] = {}
    elif method == "tools/list":
        response["result"] = {"tools": backend.tools}
    elif method == "tools/call":
        try:
            params = request.get("params", {})
            if not isinstance(params, dict) or not isinstance(params.get("arguments", {}), dict):
                raise ValueError("Invalid tool arguments")
            value = backend.call(params.get("name"), params.get("arguments", {}))
            error = value.get("status") in ("fail", "failed")
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            value, error = {"error": str(exc)}, True
        response["result"] = {"content": [{"type": "text", "text": json.dumps(value)}], "isError": error}
    else:
        response["error"] = {"code": -32601, "message": "Method not found"}
    return response


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--engine", choices=["bevy", "unity", "unreal"], required=True)
    p.add_argument("--tool", required=True, type=Path)
    p.add_argument("--build-tool", type=Path)
    p.add_argument("--output", type=Path)
    p.add_argument("--timeout", type=int, default=900)
    a = p.parse_args()
    try:
        if a.engine == "bevy":
            if a.output or a.build_tool:
                raise ValueError("Bevy control takes only a trusted worker executable")
            backend = Bevy(a.tool)
        else:
            if a.output is None:
                raise ValueError("Native qualification requires a pre-authorized output")
            backend = Native(a.engine, a.tool, a.output, a.build_tool, a.timeout)
    except (ValueError, OSError) as exc:
        p.error(str(exc))
    try:
        while True:
            line = sys.stdin.buffer.readline(MAX_FRAME + 1)
            if not line:
                return 0
            if len(line) > MAX_FRAME:
                return 1
            try:
                response = dispatch(json.loads(line), backend)
            except (ValueError, RecursionError):
                response = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Invalid JSON"}}
            if response is not None:
                print(json.dumps(response), flush=True)
    finally:
        backend.close()


if __name__ == "__main__":
    raise SystemExit(main())
