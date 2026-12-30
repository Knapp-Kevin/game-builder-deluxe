import json
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
import unittest

from pipelines.probe_unreal_mcp import Probe


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.methods.append(body["method"])
        if self.server.mode == "redirect":
            self.send_response(302)
            self.send_header("Location", "http://127.0.0.1:1/other")
            self.end_headers()
            return
        if body["method"] == "notifications/initialized":
            self.send_response(202)
            self.end_headers()
            return
        if body["method"] == "initialize":
            result = {"protocolVersion": "2025-06-18", "capabilities": {"tools": {}}}
        elif body["method"] == "tools/list":
            result = {"tools": [{"name": "inspect_scene"}, {"name": "mutable_tool_not_called"}]}
        else:
            self.send_error(500)
            return
        identity = body["id"] + (1 if self.server.mode == "wrong-id" else 0)
        data = json.dumps({"jsonrpc":"2.0", "id":identity, "result":result}).encode()
        self.send_response(200)
        self.send_header("Mcp-Session-Id", "fixture-session")
        if self.server.mode == "sse":
            self.send_header("Content-Type", "text/event-stream")
            data = b"event: message\ndata: " + data + b"\n\n"
        else:
            self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_DELETE(self):
        self.server.methods.append("DELETE")
        self.send_response(204)
        self.end_headers()


class UnrealProbeTests(unittest.TestCase):
    def server(self, mode):
        server = HTTPServer(("127.0.0.1",0),Handler)
        server.mode, server.methods = mode, []
        thread = threading.Thread(target=server.serve_forever,daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(thread.join, 2)
        self.addCleanup(server.shutdown)
        return server

    def test_json_inventory_no_tool_execution(self):
        server = self.server("json")
        result = Probe(server.server_port).inventory()
        self.assertEqual(result["tools"], ["inspect_scene","mutable_tool_not_called"])
        self.assertEqual(result["authorization"], "not established")
        self.assertEqual(server.methods, ["initialize","notifications/initialized","tools/list","DELETE"])

    def test_sse_inventory(self):
        server = self.server("sse")
        self.assertEqual(len(Probe(server.server_port).inventory()["tools"]), 2)

    def test_redirect_rejected(self):
        server = self.server("redirect")
        with self.assertRaisesRegex(ValueError,"HTTP status"):
            Probe(server.server_port).inventory()
        self.assertEqual(server.methods, ["initialize"])

    def test_wrong_rpc_id_rejected(self):
        server = self.server("wrong-id")
        with self.assertRaisesRegex(ValueError,"validation"):
            Probe(server.server_port).inventory()
        self.assertEqual(server.methods, ["initialize","DELETE"])
