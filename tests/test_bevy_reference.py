from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest
from pipelines.bevy_reference_mcp import Examples, dispatch
from pipelines.configure_mcp import bindings

ROOT = Path(__file__).resolve().parents[1]


class BevyReferenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "examples"
        self.root.mkdir()
        (self.root / "2d").mkdir()
        (self.root / "2d/game.rs").write_text("fn main() {}\n")
        (self.root.parent / "outside.rs").write_text("private fixture")
        self.examples = Examples(self.root)

    def test_list_read(self):
        self.assertEqual(self.examples.list(), ["2d/game.rs"])
        self.assertEqual(self.examples.read("2d/game.rs"), "fn main() {}\n")

    def test_path_escape(self):
        for path in ("../outside.rs", "/outside.rs", "2d/../2d/game.rs", "C:/outside.rs", "2d\\game.rs", "2d//game.rs"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.examples.read(path)

    def test_symlink(self):
        try:
            (self.root / "link.rs").symlink_to(self.root.parent / "outside.rs")
        except (OSError, NotImplementedError):
            self.skipTest("Symlinks unavailable")
        self.assertNotIn("link.rs", self.examples.list())
        with self.assertRaises(ValueError):
            self.examples.read("link.rs")

    def test_size_limit(self):
        (self.root / "large.rs").write_bytes(b"x" * (128 * 1024 + 1))
        with self.assertRaises(ValueError):
            self.examples.read("large.rs")

    def test_dispatch_invalid(self):
        result = dispatch({"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"read_bevy_example","arguments":{"path":"../outside.rs"}}},self.examples)
        self.assertTrue(result["result"]["isError"])

    def test_stdio_with_generated_config(self):
        manifest = json.loads((ROOT / "manifest.json").read_text())
        binding = bindings(manifest, {"bevy-reference"}, bevy_examples=self.root)["bevy-reference"]
        requests = [{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}},
                    {"jsonrpc":"2.0","method":"notifications/initialized"},
                    {"jsonrpc":"2.0","id":2,"method":"tools/list"},
                    {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"read_bevy_example","arguments":{"path":"2d/game.rs"}}}]
        proc = subprocess.run([binding["command"],*binding["args"]],input="\n".join(map(json.dumps,requests))+"\n",text=True,capture_output=True,timeout=10,check=True)
        results = [json.loads(row) for row in proc.stdout.splitlines()]
        self.assertEqual([r["id"] for r in results],[1,2,3])
        self.assertEqual(len(results[1]["result"]["tools"]),2)
        self.assertEqual(results[2]["result"]["content"][0]["text"],"fn main() {}\n")

    def test_held_routes_fail_closed(self):
        manifest = json.loads((ROOT / "manifest.json").read_text())
        for name in ("threejs", "bevy"):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError,"held"):
                bindings(manifest,{name})
