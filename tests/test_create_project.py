import tempfile
import unittest
from pathlib import Path
from pipelines.create_project import create, starters

class ProjectFactoryTests(unittest.TestCase):
    def test_engine_coverage(self):
        ids={s["id"] for s in starters()}
        self.assertEqual(ids,{"godot-2d","godot-hd2d","godot-3d","unity","unreal","bevy","phaser","threejs"})

    def test_materialize_every_starter(self):
        with tempfile.TemporaryDirectory() as directory:
            for entry in starters():
                dest=Path(directory)/entry["id"]
                result=create(entry["id"],dest)
                self.assertGreater(result["files"],0)
                self.assertTrue((dest/"README.md").is_file())
                self.assertFalse((dest/"node_modules").exists())
                with self.assertRaises(ValueError):
                    create(entry["id"],dest)

    def test_unknown_engine(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                create("../arbitrary",Path(directory)/"new")
