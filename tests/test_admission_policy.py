import unittest
import copy
import hashlib
import json
import tempfile
from pathlib import Path

from pipelines.audit_licenses import admission_allowed, audit_source_package_lock, ROOT


class AdmissionPolicyTests(unittest.TestCase):
    def test_mit_tree_only(self):
        self.assertTrue(admission_allowed({"name":"example","path":"external/example","license":"MIT"}))
        self.assertFalse(admission_allowed({"name":"example","path":"isolated/example","license":"MIT"}))
        self.assertFalse(admission_allowed({"name":"example","path":"external/example","license":"Apache-2.0","source_only":True}))

    def test_non_mit_isolation_and_no_unsupported_license(self):
        for license_id in ("Apache-2.0","BSD-3-Clause"):
            item={"name":"example","path":"isolated/example","license":license_id,"source_only":True}
            self.assertTrue(admission_allowed(item))
            self.assertFalse(admission_allowed({**item,"source_only":False}))
            self.assertFalse(admission_allowed({**item,"path":"external/example"}))
        self.assertFalse(admission_allowed({"name":"example","path":"isolated/example","license":"OFL-1.1","source_only":True}))
        self.assertFalse(admission_allowed({"name":"../example","path":"isolated/../example","license":"Apache-2.0","source_only":True}))


class ScopedSourcePackagePolicyTests(unittest.TestCase):
    def test_current_lock_and_fail_closed(self):
        manifest = json.loads((ROOT / "manifest.json").read_text())
        notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text()
        self.assertEqual(audit_source_package_lock(ROOT, manifest, notices), [])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            file = root / "source-packages.lock.json"
            file.write_bytes((ROOT / file.name).read_bytes())
            self.assertIn("unregistered source package lock", audit_source_package_lock(root, {}, notices))
            file.write_bytes(file.read_bytes() + b" ")
            self.assertIn("source package lock hash mismatch", audit_source_package_lock(root, manifest, notices))
            lock = json.loads(file.read_bytes())
            lock["packages"][0]["runtime_enabled"] = True
            file.write_text(json.dumps(lock))
            changed = copy.deepcopy(manifest)
            changed["source_package_lock"]["sha256"] = hashlib.sha256(file.read_bytes()).hexdigest()
            errors = audit_source_package_lock(root, changed, notices)
            self.assertIn("disallowed source package: dcc-mcp-unity-wheel", errors)
        self.assertTrue(audit_source_package_lock(ROOT, manifest, notices.replace("Copyright (c) 2026 loonghao", "Copyright altered")))
        self.assertIn("source package license notice mismatch: ### dcc-mcp-unreal-native-source: NOTICE",
                      audit_source_package_lock(ROOT, manifest, notices.replace("appreciated but optional", "changed")))

    def test_isolated_scopes_fail_closed(self):
        manifest = json.loads((ROOT / "manifest.json").read_text())
        notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text()
        self.assertEqual(audit_source_package_lock(ROOT, manifest, notices, isolated=True), [])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            lock = json.loads((ROOT / "isolated-source-packages.lock.json").read_text())
            file = root / "isolated-source-packages.lock.json"
            for mutation in ({"license":"MIT"}, {"runtime_enabled":True}, {"isolation":"none"}, {"kind":"wheel"}):
                changed_lock = copy.deepcopy(lock)
                changed_lock["packages"][0].update(mutation)
                file.write_text(json.dumps(changed_lock))
                changed = copy.deepcopy(manifest)
                changed["isolated_source_package_lock"]["sha256"] = hashlib.sha256(file.read_bytes()).hexdigest()
                self.assertIn("disallowed source package: kokoro-python-source",
                              audit_source_package_lock(root, changed, notices, isolated=True))
            self.assertTrue(audit_source_package_lock(root, {}, notices, isolated=True))

    def test_gamefactory_scopes_are_inert_and_disjoint(self):
        lock = json.loads((ROOT / "isolated-source-packages.lock.json").read_text())
        entries = [item for item in lock["packages"] if item["name"].startswith("gamefactory-3a-")]
        self.assertEqual(len(entries), 50)
        files = set()
        for item in entries:
            self.assertEqual(item["commit"], "b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5")
            self.assertEqual(item["license"], "Apache-2.0")
            self.assertEqual(item["kind"], "git-subtree")
            self.assertTrue(item["source_only"])
            self.assertFalse(item["runtime_enabled"])
            self.assertEqual(item["isolation"], "external-process-only")
            self.assertFalse(files.intersection(item["files"]))
            files.update(item["files"])
        self.assertEqual(len(files), 769)
        forbidden = ("world_mirror_utils/", "/effect_tree/", "/retarget_utils/",
                     "/funcs/load/", "/funcs/placement/", "scripts/", "test_data/",
                     "extensions/exe2code/", "code_asset.py")
        self.assertFalse([path for path in files if any(s in path for s in forbidden
                         if s not in ("scripts/", "extensions/exe2code/"))])
        self.assertFalse([path for path in files if path.startswith(("scripts/", "extensions/"))])
        trellis = next(item for item in entries if item["name"] == "gamefactory-3a-trellis2-code")
        self.assertEqual(len(trellis["upstream_provenance"]), 2)
        self.assertEqual(len(trellis["licenses"]), 3)
