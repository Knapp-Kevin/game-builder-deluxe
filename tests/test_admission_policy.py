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
