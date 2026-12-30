import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from pipelines.configure_mcp import bindings
from pipelines.engine_control_mcp import Native, dispatch

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "manifest.json").read_text())


def req(name, args=None, ident=1):
    return {"jsonrpc": "2.0", "id": ident, "method": "tools/call",
            "params": {"name": name, "arguments": args or {}}}


class NativeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.output = Path(self.temp.name) / "new"

    def test_native_fixed_authority(self):
        backend = Native("unity", sys.executable, self.output)
        with patch("pipelines.engine_control_mcp.qualify", return_value={"status": "pass", "stages": [{"name": "build", "status": "pass"}]}) as run:
            self.assertTrue(dispatch(req("run_qualification", {"output": "elsewhere"}), backend)["result"]["isError"])
            self.assertFalse(dispatch(req("qualification_status"), backend)["result"]["isError"])
            run.assert_not_called()
            self.assertFalse(dispatch(req("run_qualification"), backend)["result"]["isError"])
            run.assert_called_once_with("unity", self.output, backend.executable, None, 900)
            self.assertTrue(dispatch(req("run_qualification"), backend)["result"]["isError"])
            self.assertEqual(run.call_count, 1)

    def test_native_failure_consumes_attempt(self):
        backend = Native("unreal", sys.executable, self.output, sys.executable)
        with patch("pipelines.engine_control_mcp.qualify", return_value={"status": "fail", "stages": []}) as run:
            self.assertTrue(dispatch(req("run_qualification"), backend)["result"]["isError"])
            self.assertTrue(dispatch(req("run_qualification"), backend)["result"]["isError"])
            self.assertEqual(run.call_count, 1)

    def test_native_invalid_path_and_tools(self):
        self.output.mkdir()
        for args in [("unity", sys.executable, self.output), ("unreal", sys.executable, self.output.parent/"missing"), ("unity", sys.executable, ROOT/"escape")]:
            with self.assertRaises(ValueError):
                Native(*args)

    def test_config_guard(self):
        for name in ("bevy-control", "unity-qualification", "unreal-qualification"):
            with self.assertRaises(ValueError):
                bindings(MANIFEST, {name})
        config = bindings(MANIFEST, {"unity-qualification"}, engine_options={"unity": {"tool": sys.executable, "output": self.output}})
        self.assertIn(str(self.output), config["unity-qualification"]["args"])
        self.assertFalse(self.output.exists())

    def test_native_stdio_inventory_without_editor(self):
        config = bindings(MANIFEST, {"unreal-qualification"}, engine_options={"unreal": {"tool": sys.executable, "build_tool": sys.executable, "output": self.output}})["unreal-qualification"]
        requests = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
                    {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                    req("qualification_status", ident=3), req("arbitrary_exec", ident=4)]
        result = subprocess.run([config["command"], *config["args"]], input="\n".join(map(json.dumps, requests))+"\n", text=True, capture_output=True, check=True, timeout=10)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        self.assertEqual([r["id"] for r in rows], [1, 2, 3, 4])
        self.assertEqual({t["name"] for t in rows[1]["result"]["tools"]}, {"qualification_status", "run_qualification"})
        self.assertTrue(rows[3]["result"]["isError"])
        self.assertFalse(self.output.exists())


    @unittest.skipUnless(sys.platform == "linux", "Executable fixture uses Unix shebang")
    def test_full_native_mcp_runner_with_fixture_executables(self):
        # Protocol/build orchestration only, not engine qualification.
        fake = Path(self.temp.name) / "fixture-editor"
        fake.write_text(r"""#!/usr/bin/env python3
from pathlib import Path
import sys
a = sys.argv[1:]
if "-executeMethod" in a:
    output = Path("Build/GBDQualification")
    output.parent.mkdir()
    output.write_text("#!/bin/sh\ninline=0\nwhile [ \"$#\" -gt 0 ]; do if [ \"$1\" = -logFile ]; then shift; printf 'GBD_UNITY_RUNTIME_PASS\\n' > \"$1\"; fi; shift; done\n")
    output.chmod(0o700)
    Path(a[a.index("-logFile")+1]).write_text("GBD_UNITY_BUILD_PASS\n")
elif "-run=pythonscript" in a:
    level = Path("Content/Maps/GBDQualification.umap")
    level.parent.mkdir(parents=True, exist_ok=True)
    level.write_text("fixture")
    print("GBD_UNREAL_MAP_PASS")
elif "-game" in a:
    print("GBD_UNREAL_RUNTIME_PASS")
elif a[0] != "GBDStarterEditor":
    sys.exit(1)
""")
        fake.chmod(0o700)
        for engine, stages in (("unity",2),("unreal",3)):
            args = {"tool": fake, "output": self.output.parent / engine}
            if engine == "unreal":
                args["build_tool"] = fake
            config = bindings(MANIFEST, {engine+"-qualification"}, engine_options={engine:args})[engine+"-qualification"]
            requests = [req("run_qualification", ident=1), req("run_qualification", ident=2)]
            result = subprocess.run([config["command"], *config["args"]], input="\n".join(map(json.dumps,requests))+"\n", text=True, capture_output=True, check=True, timeout=15)
            rows = [json.loads(line) for line in result.stdout.splitlines()]
            self.assertFalse(rows[0]["result"]["isError"], rows)
            self.assertTrue(rows[1]["result"]["isError"])
            report = json.loads((args["output"] / "qualification.json").read_text())
            self.assertEqual(len(report["stages"]), stages)
            self.assertEqual(report["status"], "pass")


class RealBevyTests(unittest.TestCase):
    @unittest.skipUnless(os.getenv("GBD_TEST_BEVY_WORKER"), "External real Bevy worker not provided")
    def test_actual_ecs_through_generated_mcp(self):
        worker = Path(os.environ["GBD_TEST_BEVY_WORKER"])
        config = bindings(MANIFEST, {"bevy-control"}, engine_options={"bevy": {"tool": worker}})["bevy-control"]
        requests = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
                    {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                    req("bevy_state", ident=3), req("bevy_move", {"direction":"right","ticks":60},4),
                    req("bevy_move", {"direction":"left","ticks":10},5),
                    req("bevy_move", {"direction":"right","ticks":True},6),
                    req("bevy_move", {"direction":"right","ticks":121},7),
                    req("bevy_move", {"direction":"right\nreset","ticks":3},8),
                    req("bevy_reset", ident=9), req("bevy_state", ident=10)]
        result = subprocess.run([config["command"], *config["args"]], input="\n".join(map(json.dumps,requests))+"\n", text=True, capture_output=True, check=True, timeout=15)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        self.assertEqual([r["id"] for r in rows], list(range(1,11)))
        self.assertEqual(len(rows[1]["result"]["tools"]),7)
        values = [json.loads(r["result"]["content"][0]["text"]) for r in rows[2:]]
        self.assertEqual(values[0], {"x":-3,"y":0,"won":False})
        self.assertTrue(values[1]["won"])
        self.assertEqual(values[1],values[2])
        for row in rows[5:8]:
            self.assertTrue(row["result"]["isError"])
        self.assertEqual(values[-2], values[0])
        self.assertEqual(values[-1], values[0])
