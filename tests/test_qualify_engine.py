import tempfile
import unittest
import sys
from pathlib import Path
from pipelines.qualify_engine import plan, run_stage, has_marker, qualify

class QualificationTests(unittest.TestCase):
    def test_native_plans(self):
        root=Path("/tmp/GBD with space")
        for windows in (False,True):
            unity=plan("unity","unity",root,root/"logs",windows=windows)
            self.assertEqual([s["name"] for s in unity],["build","runtime"])
            self.assertIn(str(root), unity[0]["argv"])
            self.assertTrue(unity[0]["artifact"].endswith(".exe") == windows)
            unreal=plan("unreal","editor",root,root/"logs","ubt",windows)
            self.assertEqual([s["name"] for s in unreal],["build","map","runtime"])
            self.assertIn("-GBDSmoke",unreal[2]["argv"])
        with self.assertRaises(ValueError):
            plan("unreal","editor",root,root)

    def test_stage_requires_marker_exit_and_artifact(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            for name,code,marker,artifact,expected in [
                ("good","print('PASS')","PASS",None,"pass"),
                ("wrong","print('NOT PASS')","PASS",None,"fail"),
                ("exit","print('PASS');raise SystemExit(2)","PASS",None,"fail"),
                ("missing","print('PASS')","PASS",str(p/"missing.bin"),"fail"),
            ]:
                stage={"name":name,"argv":[sys.executable,"-c",code],"marker":marker,"artifact":artifact}
                result=run_stage(stage,p,p,5)
                self.assertEqual(result["status"],expected)
                self.assertEqual(len(result["logs"][0]["sha256"]),64)

    def test_timeout(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            result=run_stage({"name":"slow","argv":[sys.executable,"-c","import time;time.sleep(10)"],"marker":"PASS"},p,p,1)
            self.assertEqual(result["status"],"fail")
            self.assertIn("timeout",result["error"])

    def test_existing_destination_not_changed(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            with self.assertRaises(ValueError):
                qualify("bevy",p,sys.executable)
