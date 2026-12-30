import unittest

from pipelines.audit_licenses import admission_allowed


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
