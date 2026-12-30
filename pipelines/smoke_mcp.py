#!/usr/bin/env python3
"""Bounded stdio MCP handshake and read-only Godot version check."""
import argparse
import json
import queue
import subprocess
import threading
from pathlib import Path


def smoke(config):
    binding = json.loads(config.read_text(encoding="utf-8"))["mcpServers"]["godot"]
    proc = subprocess.Popen([binding["command"], *binding["args"]], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, text=True, encoding="utf-8")
    messages = queue.Queue()

    def read():
        for line in proc.stdout:
            messages.put(line)

    threading.Thread(target=read, daemon=True).start()

    def send(message):
        proc.stdin.write(json.dumps({"jsonrpc": "2.0", **message}) + "\n")
        proc.stdin.flush()

    def request(number, method, params):
        send(dict(id=number, method=method, params=params))
        response = json.loads(messages.get(timeout=20))
        if response.get("id") != number or "error" in response:
            raise ValueError(f"Unexpected MCP response: {response}")
        return response["result"]

    try:
        init = request(1, "initialize", {"protocolVersion": "2024-11-05",
                       "capabilities": {}, "clientInfo": {"name": "gbd-smoke", "version": "1"}})
        send({"method": "notifications/initialized"})
        tools = request(2, "tools/list", {})["tools"]
        if not any(tool["name"] == "get_godot_version" for tool in tools):
            raise ValueError("Godot version tool is missing")
        version = request(3, "tools/call", {"name": "get_godot_version", "arguments": {}})
        if version.get("isError") or not version.get("content"):
            raise ValueError("Godot version call failed")
        print(json.dumps({"status": "pass", "server": init["serverInfo"], "tool_count": len(tools), "godot": version}, indent=2))
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    smoke(parser.parse_args().config)
