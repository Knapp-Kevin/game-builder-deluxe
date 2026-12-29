import json
import struct
import tempfile
import unittest
from pathlib import Path
from pipelines.validate_assets import validate_png, validate_glb

class AssetValidationTests(unittest.TestCase):
    def test_png_alpha(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sprite.png"
            path.write_bytes(b"\\x89PNG\\r\\n\\x1a\\n" + struct.pack(">I", 13) + b"IHDR" + struct.pack(">IIBBBBB", 16, 16, 8, 6, 0, 0, 0) + b"\\0" * 4)
            self.assertEqual(validate_png(path, 128, True)["width"], 16)

    def test_png_without_alpha_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sprite.png"
            path.write_bytes(b"\\x89PNG\\r\\n\\x1a\\n" + struct.pack(">I", 13) + b"IHDR" + struct.pack(">IIBBBBB", 16, 16, 8, 2, 0, 0, 0) + b"\\0" * 4)
            with self.assertRaises(ValueError):
                validate_png(path, 128, True)

    def test_glb_triangle_budget(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "asset.glb"
            document = {"asset":{"version":"2.0"},"accessors":[{"count":6}],"meshes":[{"primitives":[{"indices":0}]}]}
            data = json.dumps(document).encode("utf-8")
            data += b" " * (-len(data) % 4)
            path.write_bytes(struct.pack("<4sII", b"glTF", 2, len(data)+20) + struct.pack("<I4s",len(data),b"JSON") + data)
            self.assertEqual(validate_glb(path, 3)["triangles"], 2)
            with self.assertRaises(ValueError):
                validate_glb(path, 1)
