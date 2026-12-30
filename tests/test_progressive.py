import copy
import json
import tempfile
import unittest
import wave
from pathlib import Path
from pipelines.validate_narrative import validate
from pipelines.external_assets import _output_path, _publish
from pipelines.kokoro_speech import validate_wav

ROOT = Path(__file__).resolve().parents[1]


class NarrativeTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT / "templates/narrative/harbor.json").read_text())

    def test_valid_graph(self):
        self.assertEqual(validate(self.plan)["endings"], 2)

    def test_unreachable(self):
        self.plan["nodes"]["lost"] = {"text": "Nothing", "choices": []}
        with self.assertRaises(ValueError):
            validate(self.plan)

    def test_identical_outcome(self):
        c = copy.deepcopy(self.plan["nodes"]["arrival"]["choices"][0])
        c["label"] = "Same result"
        self.plan["nodes"]["arrival"]["choices"].append(c)
        with self.assertRaises(ValueError):
            validate(self.plan)

    def test_bad_state(self):
        self.plan["nodes"]["arrival"]["choices"][0]["effects"]["bridge_open"] = 1
        with self.assertRaises(ValueError):
            validate(self.plan)

    def test_trapped_cycle(self):
        self.plan["nodes"]["bridge"]["choices"] = [{"label":"Stay", "target":"bridge", "effects":{}}]
        with self.assertRaises(ValueError):
            validate(self.plan)


class AdapterTests(unittest.TestCase):
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d)/"a.png", Path(d)/"b.png"
            a.write_bytes(b"new"); b.write_bytes(b"existing")
            with self.assertRaises(ValueError):
                _output_path(b, ".png")
            with self.assertRaises(FileExistsError):
                _publish(a,b)
            self.assertEqual(b.read_bytes(), b"existing")

    def test_wav_qualification(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"test.wav"
            with wave.open(str(path),"wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000)
                w.writeframes(b"\x01\x02"*4800)
            self.assertEqual(validate_wav(path)["frames"], 4800)

    def test_silent_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"silent.wav"
            with wave.open(str(path),"wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000)
                w.writeframes(b"\x00\x00"*4800)
            with self.assertRaises(ValueError):
                validate_wav(path)
