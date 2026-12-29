import json
import struct
import tempfile
import unittest
import zlib
from pathlib import Path
from pipelines.validate_assets import validate_png, validate_glb

def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

def png(color):
    channels = {2: 3, 6: 4}[color]
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 16, 16, 8, color, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(16 * (16 * channels + 1)))) + chunk(b"IEND", b""))

def glb():
    binary = struct.pack("<18f", *([0, 0, 0, 1, 0, 0, 0, 1, 0] * 2))
    doc = {"asset":{"version":"2.0"},"buffers":[{"byteLength":len(binary)}],
           "bufferViews":[{"buffer":0,"byteLength":len(binary)}],
           "accessors":[{"count":6,"componentType":5126,"type":"VEC3","bufferView":0}],
           "meshes":[{"primitives":[{"attributes":{"POSITION":0}}]}]}
    data = json.dumps(doc).encode()
    data += b" " * (-len(data) % 4)
    return struct.pack("<4sII", b"glTF", 2, len(data)+len(binary)+28) + struct.pack("<I4s",len(data),b"JSON") + data + struct.pack("<I4s", len(binary), b"BIN\0") + binary

class AssetValidationTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.path = Path(self.folder.name)

    def test_png_alpha(self):
        p = self.path / "sprite.png"
        p.write_bytes(png(6))
        self.assertEqual(validate_png(p, 128, True)["width"], 16)

    def test_png_without_alpha_rejected(self):
        p = self.path / "sprite.png"
        p.write_bytes(png(2))
        with self.assertRaises(ValueError):
            validate_png(p, 128, True)

    def test_corrupt_and_truncated_png_rejected(self):
        p = self.path / "sprite.png"
        for data in (png(6)[:-5], png(6)[:-1] + b"x"):
            p.write_bytes(data)
            with self.assertRaises(ValueError):
                validate_png(p, 128, True)

    def test_glb_triangle_budget(self):
        p = self.path / "asset.glb"
        p.write_bytes(glb())
        self.assertEqual(validate_glb(p, 3)["triangles"], 2)
        with self.assertRaises(ValueError):
            validate_glb(p, 1)

    def test_truncated_glb(self):
        p = self.path / "asset.glb"
        p.write_bytes(glb()[:-1])
        with self.assertRaises(ValueError):
            validate_glb(p, 3)

if __name__ == "__main__":
    unittest.main()
