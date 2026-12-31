"""Documentation-only consistency checks for badges and the source inventory."""
import json
import unittest
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]


class ReadmeInventoryTests(unittest.TestCase):
    def test_readme_badges_and_inventory_match_registry(self):
        manifest = json.loads((ROOT / "manifest.json").read_text())
        readme = (ROOT / "README.md").read_text()
        badges = readme.split("Building a game with AI", 1)[0]
        starters = manifest["engine_starters"]
        engines = {item["engine"] for item in starters}
        smoke = {item["engine"] for item in starters
                 if "headless" in item["qualification"].lower()
                 and "playtest" in item["qualification"].lower()
                 and "passed" in item["qualification"].lower()
                 and "execution pending" not in item["qualification"].lower()}
        mit = len(json.loads((ROOT / manifest["source_package_lock"]["path"]).read_text())["packages"])
        isolated_entries = json.loads((ROOT / manifest["isolated_source_package_lock"]["path"]).read_text())["packages"]
        isolated = len(isolated_entries)
        links = manifest["submodules"]
        mit_links = sum(x["license"] == "MIT" for x in links)
        isolated_links = len(links) - mit_links
        for label, value in (
            ("root license", manifest["root_license"]),
            ("engine targets", str(len(engines))),
            ("engine starters", str(len(starters))),
            ("headless smoke targets", f"{len(smoke)} of {len(engines)}"),
            ("source references", str(len(links) + mit + isolated)),
        ):
            with self.subTest(label=label):
                self.assertIn(f"https://img.shields.io/badge/{quote(label)}-{quote(value)}-", badges)
        for fragment in (
            f"{mit_links} MIT Gitlinks",
            f"{isolated_links} isolated Apache-2.0 Gitlinks",
            f"{mit} scoped MIT source/package references",
            f"{sum(e['license'] == 'Apache-2.0' for e in isolated_entries)} isolated Apache-2.0 source references",
            f"{sum(e['license'] == 'BSD-3-Clause' for e in isolated_entries)} isolated BSD-3-Clause source reference",
        ):
            self.assertIn(fragment, readme)
        self.assertIn("[![Security reporting: private]", badges)
        self.assertIn("GitHub private vulnerability reporting", (ROOT / "SECURITY.md").read_text())

    def test_capability_crosswalk_is_exact_registry_projection(self):
        from collections import Counter
        manifest = json.loads((ROOT / "manifest.json").read_text())
        data = json.loads((ROOT / "docs/evidence/capability-coverage.json").read_text())
        refs = data["references"]
        expected = []
        for entry in manifest["submodules"]:
            expected.append(("gitlink", entry["name"], entry["url"], entry["commit"], entry["license"], entry["path"]))
        for key in ("source_package_lock", "isolated_source_package_lock"):
            lock = json.loads((ROOT / manifest[key]["path"]).read_text())
            for entry in lock["packages"]:
                expected.append(("source-scope", entry["name"], entry["repository"], entry["commit"], entry["license"], entry["source_path"]))
        def normalize(url):
            return url.split("github.com/")[1].removesuffix(".git").lower()
        self.assertCountEqual(
            [(k, n, normalize(r), c, l, p) for k, n, r, c, l, p in expected],
            [(r["kind"], r["name"], r["repository"], r["commit"], r["license"], r["source_path"]) for r in refs])
        self.assertEqual(Counter(r["domain"] for r in refs),
                         {d["name"]: d["references"] for d in data["domains"]})
        readme = (ROOT / "README.md").read_text()
        self.assertIn(f"all {len(refs)} references from {len({r['repository'] for r in refs})} upstream repositories to {len(data['domains'])} lifecycle domains", readme)
        self.assertIn("docs/CAPABILITY_COVERAGE.md", readme)

    def test_targeted_workflow_evidence_matches_reproducer_and_boundaries(self):
        import hashlib
        evidence = json.loads((ROOT / "docs/evidence/workflow-reproduction.json").read_text())
        self.assertEqual(evidence["reproducer_sha256"],
                         hashlib.sha256((ROOT / "tests/reproduce_workflow.py").read_bytes()).hexdigest())
        self.assertTrue(evidence["identical_runs"])
        self.assertEqual(len(evidence["runs"]), 2)
        self.assertEqual(*evidence["runs"])
        for run in evidence["runs"]:
            self.assertEqual(set(run["projects"]), {"godot-2d", "godot-hd2d", "godot-3d"})
            self.assertTrue(all(p["smoke"] == "PLAYTEST PASS" and p["existing_output_rejected"]
                                for p in run["projects"].values()))
            self.assertTrue(run["truncated_png_rejected"] and run["triangle_budget_rejected"])
            self.assertEqual(run["godot_asset_handoff"], "ASSET HANDOFF PASS")
        scopes = {e["name"]: e for lock in ("source-packages.lock.json", "isolated-source-packages.lock.json")
                  for e in json.loads((ROOT / lock).read_text())["packages"]}
        for name, count, license_id in (
                ("texturecraft-mesh-map-source", 16, "MIT"),
                ("texturecraft-cage-source", 5, "MIT"),
                ("texturecraft-ray-tracing-source", 9, "MIT"),
                ("in-toto-attestation-models-source", 6, "Apache-2.0")):
            entry = scopes[name]
            self.assertEqual(len(entry["files"]), count)
            self.assertEqual(entry["license"], license_id)
            self.assertTrue(entry["source_only"])
            self.assertFalse(entry["runtime_enabled"])

    def test_production_evidence_and_source_admissions(self):
        import hashlib
        evidence = json.loads((ROOT / "docs/evidence/production-qualification.json").read_text())
        self.assertEqual(evidence["reproducer_sha256"],
                         hashlib.sha256((ROOT / "tests/reproduce_production_checks.py").read_bytes()).hexdigest())
        self.assertTrue(evidence["identical_runs"])
        self.assertEqual(len(evidence["runs"]), 2)
        self.assertEqual(*evidence["runs"])
        for run in evidence["runs"]:
            self.assertEqual(run["blender"]["uv"]["interior_overlap_pairs"], 0)
            self.assertEqual(run["blender"]["uv"]["nondegenerate_faces"], 6)
            self.assertEqual(set(run["map_sha256"]), {"base_color.png", "normal.png", "roughness.png", "metallic.png"})
            self.assertEqual(len(run["blender"]["retarget"]["frames"]), 3)
            self.assertEqual(run["first_changed_tick"], 140)
            self.assertEqual(run["replay_ticks"], 180)
            self.assertNotEqual(run["changed_trace_sha256"], run["replay_sha256"])
            self.assertEqual(run["package_smoke"], "PLAYTEST PASS")
            self.assertEqual(len(run["package_entries"]), 5)
        scopes = {e["name"]: e for lock in ("source-packages.lock.json", "isolated-source-packages.lock.json")
                  for e in json.loads((ROOT / lock).read_text())["packages"]}
        for name, count, license_id in (
                ("openabf-uv-parameterization-source", 20, "Apache-2.0"),
                ("texturecraft-bake-settings-source", 37, "MIT"),
                ("netfox-property-snapshot-source", 9, "MIT"),
                ("netfox-rollback-source", 7, "MIT"),
                ("node-archiver-packaging-source", 6, "MIT")):
            entry = scopes[name]
            self.assertEqual(len(entry["files"]), count)
            self.assertEqual(entry["license"], license_id)
            self.assertTrue(entry["source_only"])
            self.assertFalse(entry["runtime_enabled"])

    def test_north_star_qualification_and_admissions(self):
        import hashlib
        evidence = json.loads((ROOT / "docs/evidence/north-star-qualification.json").read_text())
        self.assertEqual(evidence["reproducer_sha256"], hashlib.sha256(
            (ROOT / "tests/reproduce_north_star_checks.py").read_bytes()).hexdigest())
        self.assertTrue(evidence["input_identical"])
        self.assertFalse(evidence["pack_identical"])  # Historical negative result, not a promotion gate.
        a, b = evidence["runs"]
        for key in ("starter_files", "input_trace_sha256", "changed_trace_sha256",
                    "first_changed_tick", "first_goal_tick", "released_x"):
            self.assertEqual(a[key], b[key])
        self.assertNotEqual(a["pack_sha256"], b["pack_sha256"])
        for run in (a, b):
            self.assertEqual(run["input_ticks"], 200)
            self.assertEqual(run["first_changed_tick"], 100)
            self.assertEqual(run["first_goal_tick"], 169)
            self.assertEqual(run["neutral_ticks"], 10)
            self.assertEqual(run["released_ticks"], 23)
            self.assertEqual(run["released_x"], 768)
            self.assertEqual(run["pack_smoke"], "PLAYTEST PASS")
            self.assertEqual(len(run["starter_files"]), 5)
            self.assertNotEqual(run["changed_trace_sha256"], run["input_trace_sha256"])
        entries = {e["name"]: e for e in json.loads(
            (ROOT / "source-packages.lock.json").read_text())["packages"]}
        for name, count in (("godot-benchmarks-physics-source", 20),
                            ("godot-benchmarks-navigation-source", 12),
                            ("gwj-accessible-options-source", 14)):
            e = entries[name]
            self.assertEqual(e["license"], "MIT")
            self.assertEqual(e["kind"], "git-subtree")
            self.assertEqual(len(e["files"]), count)
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
        self.assertIn("FAIL / OPEN", (ROOT / "docs/NORTH_STAR_QUALIFICATION.md").read_text())
