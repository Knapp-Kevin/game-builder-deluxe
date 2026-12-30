#!/usr/bin/env python3
"""Read-only protocol inventory for an independently started Unreal MCP endpoint.

Fixed literal IPv4 loopback, no redirects/proxies, no arbitrary tools or resources.
Does not launch the editor, enable a plugin, or establish endpoint authorization.
"""
import argparse
import http.client
import json
import re

MAX_BODY = 256 * 1024
VERSION = "2025-06-18"


class Probe:
    def __init__(self, port=8000, timeout=5):
        if type(port) is not int or not 1 <= port <= 65535 or not 1 <= timeout <= 15:
            raise ValueError("Invalid port or timeout")
        self.port, self.timeout, self.session = port, timeout, None

    def request(self, method, params, ident=None):
        body = {"jsonrpc": "2.0", "method": method, "params": params}
        if ident is not None:
            body["id"] = ident
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=self.timeout)
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                   "MCP-Protocol-Version": VERSION}
        if self.session:
            headers["Mcp-Session-Id"] = self.session
        try:
            conn.request("POST", "/mcp", json.dumps(body), headers)
            response = conn.getresponse()
            if ident is None:
                if response.status != 202:
                    raise ValueError("Notification was not accepted")
                return {}
            if response.status != 200:
                raise ValueError(f"Unexpected HTTP status: {response.status}")
            session = response.getheader("Mcp-Session-Id")
            if session:
                if not re.fullmatch(r"[!-~]{1,256}", session) or (self.session and session != self.session):
                    raise ValueError("Invalid or changed MCP session")
                self.session = session
            kind = response.getheader("Content-Type", "").split(";")[0].strip().lower()
            if kind == "application/json":
                data = response.read(MAX_BODY + 1)
            elif kind == "text/event-stream":
                # Read one bounded complete event, not an indefinitely open stream.
                chunks, total = [], 0
                while True:
                    line = response.readline(MAX_BODY + 1 - total)
                    total += len(line)
                    if total >= MAX_BODY or not line:
                        raise ValueError("SSE response incomplete or oversized")
                    if line.strip() == b"" and chunks:
                        break
                    if line.startswith(b"data:"):
                        chunks.append(line[5:].strip())
                data = b"\n".join(chunks)
            else:
                raise ValueError("Unsupported content type")
            if len(data) > MAX_BODY:
                raise ValueError("MCP response exceeds limit")
            result = json.loads(data)
            if (not isinstance(result, dict) or result.get("jsonrpc") != "2.0"
                    or type(result.get("id")) is not int or result["id"] != ident
                    or "error" in result or not isinstance(result.get("result"), dict)):
                raise ValueError("MCP response failed validation")
            return result["result"]
        finally:
            conn.close()

    def close(self):
        if not self.session:
            return
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=self.timeout)
        try:
            conn.request("DELETE", "/mcp", headers={"Mcp-Session-Id": self.session, "MCP-Protocol-Version": VERSION})
            response = conn.getresponse()
            if response.status not in (200, 202, 204, 405):
                raise ValueError(f"Session termination rejected: {response.status}")
        finally:
            conn.close()
            self.session = None

    def inventory(self):
        try:
            info = self.request("initialize", {"protocolVersion": VERSION, "capabilities": {},
                                "clientInfo": {"name": "gbd-unreal-inventory", "version": "0.1.0"}}, 1)
            if info.get("protocolVersion") != VERSION or not isinstance(info.get("capabilities"), dict):
                raise ValueError("Unsupported MCP protocol")
            self.request("notifications/initialized", {})
            tools = self.request("tools/list", {}, 2)
            if "nextCursor" in tools:
                raise ValueError("Paginated catalogs require separate review; inventory incomplete")
            names = tools.get("tools")
            if not isinstance(names, list) or len(names) > 1000:
                raise ValueError("Invalid tool inventory")
            result = []
            for entry in names:
                name = entry.get("name") if isinstance(entry, dict) else None
                if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,128}", name):
                    raise ValueError("Unrecognized tool name")
                result.append(name)
            if len(set(result)) != len(result):
                raise ValueError("Duplicate tool names")
            return {"protocol": VERSION, "tools": sorted(result), "execution": "not tested",
                    "authorization": "not established"}
        finally:
            self.close()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--port", type=int, default=8000)
    p.add_argument("--timeout", type=int, default=5)
    a = p.parse_args()
    try:
        print(json.dumps(Probe(a.port, a.timeout).inventory(), indent=2))
    except (OSError, ValueError, http.client.HTTPException) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
