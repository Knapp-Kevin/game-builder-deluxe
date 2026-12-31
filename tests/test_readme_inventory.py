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

    def test_godot_closure_evidence_and_stable_scene_identity(self):
        import hashlib
        evidence = json.loads((ROOT / "docs/evidence/godot-closure-qualification.json").read_text())
        self.assertEqual(evidence["reproducer_sha256"], hashlib.sha256(
            (ROOT / "tests/reproduce_godot_closure.py").read_bytes()).hexdigest())
        self.assertTrue(evidence["fixed_pack_identical"])
        self.assertEqual(evidence["stable_node_id"], 1)
        old_a, old_b = evidence["unassigned_runs"]
        a, b = evidence["fixed_runs"]
        self.assertNotEqual(old_a["pack_sha256"], old_b["pack_sha256"])
        self.assertEqual(a, b)
        self.assertEqual(a["pack_bytes"], 6044)
        self.assertEqual(len(a["entry_sha256"]), 8)
        self.assertEqual(a["smoke"], "PLAYTEST PASS")
        self.assertEqual(old_a["source"], old_b["source"])
        self.assertEqual([p for p in a["source"] if a["source"][p] != old_a["source"][p]],
                         ["main.tscn"])
        drift = evidence["root_cause"]
        self.assertEqual(drift["field"], "node_ids")
        self.assertNotEqual(*drift["unassigned_ids"])
        self.assertEqual([p for p in old_a["entry_sha256"]
                          if old_a["entry_sha256"][p] != old_b["entry_sha256"][p]],
                         [drift["entry"]])
        scene = ROOT / "templates/2d-top-down/main.tscn"
        self.assertIn('type="Node2D" unique_id=1]', scene.read_text())
        self.assertEqual(hashlib.sha256(scene.read_bytes()).hexdigest(), a["source"]["main.tscn"])
        self.assertEqual(len(evidence["input_runs"]), 2)
        self.assertEqual(*evidence["input_runs"])
        for run in evidence["input_runs"]:
            self.assertEqual(run["initial"], run["reloaded"])
            self.assertTrue(run["goal"][2])
            self.assertTrue(run["killed_after_goal"])
            self.assertTrue(run["interrupt_exit_nonzero"])
            self.assertTrue(run["restart_initial_matches"])
            self.assertEqual(run["reload_error"], 0)
            self.assertEqual(run["keyboard"], run["conflict"])
            self.assertEqual(run["dpad"], run["deadzone"])
            self.assertEqual(run["analog"], run["analog_released"])
        self.assertFalse(evidence["host"]["dev_input_present"])
        self.assertFalse(evidence["host"]["display_present"])
        self.assertEqual(len(evidence["benchmark_runs"]), 3)
        for run in evidence["benchmark_runs"]:
            self.assertEqual(run["seed"], 20261231)
            self.assertEqual(run["static_colliders"], 256)
            self.assertEqual(run["obstacles"], 296)
            self.assertEqual(len(run["workloads"]), 4)
            self.assertEqual([w["queries"] for w in run["workloads"]], [64, 256, 8, 32])
            self.assertEqual([w.get("hits_per_sample") for w in run["workloads"][:2]], [32, 128])
            self.assertEqual([w.get("path_points_per_sample") for w in run["workloads"][2:]], [429, 1753])
            for w in run["workloads"]:
                ordered = sorted(w["samples_us"])
                self.assertEqual(len(ordered), 120)
                self.assertEqual(w["p50_us"], ordered[59])
                self.assertEqual(w["p95_us"], ordered[113])
                self.assertEqual(w["p99_us"], ordered[118])
                self.assertGreater(w["queries_per_second"], 0)

    def test_godot_delivery_recovery_evidence_boundaries(self):
        import hashlib
        e = json.loads((ROOT / "docs/evidence/godot-delivery-recovery.json").read_text())
        for field, script in [("reproducer_sha256", "reproduce_godot_delivery_recovery.py"),
                              ("helper_sha256", "reproduce_godot_closure.py")]:
            self.assertEqual(e[field], hashlib.sha256((ROOT / "tests" / script).read_bytes()).hexdigest())
        self.assertEqual(e["physical_playtest"], "NOT_RUN")
        self.assertEqual(e["official_release_template"], "NOT_RUN")
        self.assertFalse(e["host"]["dev_input_present"])
        self.assertFalse(e["host"]["display_present"])
        self.assertNotEqual(e["negative_export"]["exit"], 0)
        self.assertTrue(e["negative_export"]["artifact_rejected"])
        self.assertEqual(len(e["packages"]), 2)
        self.assertEqual(*e["packages"])
        package = e["packages"][0]
        self.assertEqual(package["export_exit"], 0)
        self.assertEqual(package["launch"], "PLAYTEST PASS")
        self.assertEqual(package["sidecar_count"], 0)
        self.assertGreater(package["embedded_pck_offset"], 0)
        self.assertGreater(package["embedded_pck_bytes"], 0)
        self.assertLessEqual(package["embedded_pck_offset"] + package["embedded_pck_bytes"], package["bytes"])
        self.assertRegex(package["sha256"], r"^[0-9a-f]{64}$")
        self.assertNotEqual(package["custom_template_sha256"], e["engine_sha256"])
        self.assertEqual(len(e["recovery_runs"]), 2)
        self.assertEqual(*e["recovery_runs"])
        state = e["recovery_runs"][0]
        self.assertEqual(state["saved"], {"version": 1, "x": 770, "y": 270, "won": True})
        self.assertEqual(state["restored"]["restored"]["state"], state["saved"])
        self.assertEqual(state["restored"]["continued"]["x"], 650)
        before, after = state["interruptions"]
        self.assertEqual([before["stage"], after["stage"]], ["before", "after"])
        self.assertTrue(before["prior_primary_unchanged"])
        self.assertFalse(after["prior_primary_unchanged"])
        self.assertTrue(before["staging_file_present"])
        self.assertFalse(after["staging_file_present"])
        self.assertEqual(before["loaded"]["restored"]["state"], state["saved"])
        self.assertEqual(after["loaded"]["restored"]["state"], state["restored"]["continued"])
        self.assertLess(before["kill_exit"], 0)
        self.assertLess(after["kill_exit"], 0)
        self.assertEqual(len(state["malformed"]), 9)
        self.assertEqual([m["case"] for m in state["malformed"]],
                         ["truncated", "unknown_schema", "out_of_bounds", "wrong_type",
                          "inconsistent_goal", "extra_field", "oversized", "missing_primary", "both_invalid"])
        for row in state["malformed"]:
            self.assertTrue(row["input_unchanged"])
            self.assertTrue(row["backup_unchanged"])
            self.assertEqual(row["result"]["source"],
                             "initial" if row["case"] == "both_invalid" else "backup.json")
            self.assertEqual(row["result"]["state"]["x"], 100 if row["case"] == "both_invalid" else 340)

    def test_godot_verified_official_release_evidence(self):
        import hashlib
        e = json.loads((ROOT / "docs/evidence/godot-official-release.json").read_text())
        for field, script in [("reproducer_sha256", "reproduce_godot_official_release.py"),
                              ("helper_sha256", "reproduce_godot_closure.py")]:
            self.assertEqual(e[field], hashlib.sha256((ROOT / "tests" / script).read_bytes()).hexdigest())
        self.assertEqual(e["godot"], e["template_version"])
        self.assertEqual(e["archive_version"], "4.8.stable")
        self.assertEqual(e["archive_size"], 1351038273)
        self.assertEqual(e["archive_sha256"], "b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78")
        self.assertEqual(len(e["archive_sha512"]), 128)
        self.assertEqual(e["member"], "templates/linux_release.x86_64")
        self.assertEqual(e["target"], "linux-x86_64")
        self.assertNotEqual(e["template_sha256"], e["editor_sha256"])
        self.assertEqual(e["template_bytes"], 75827976)
        self.assertTrue(e["raw_executable_identical"])
        self.assertEqual(len(e["runs"]), 2)
        self.assertEqual(*e["runs"])
        r = e["runs"][0]
        self.assertEqual(r["executable_bytes"], 75834024)
        self.assertEqual(r["embedded_pck_offset"], e["template_bytes"])
        self.assertEqual(r["embedded_pck_offset"] + r["embedded_pck_bytes"], r["executable_bytes"])
        self.assertEqual(r["executable_sha256"], "19d1395af9b97e741250d1856f5ff3e90470582547c403197ae9624b10bff1f1")
        self.assertEqual(r["export_exit"], 0)
        self.assertEqual(r["launch"], "PLAYTEST PASS")
        self.assertEqual(r["sidecar_count"], 0)
        for key in ("clean_machine", "distribution", "physical_playtest"):
            self.assertEqual(e[key], "NOT_RUN")
        self.assertIn("docs/GODOT_RELEASE_PERFORMANCE.md", (ROOT / "README.md").read_text())
        self.assertIn("docs/ACTIVE_BUILD_READINESS.md", (ROOT / "README.md").read_text())

    def test_godot_integrated_gameplay_baseline_preserves_outliers(self):
        import hashlib
        import math
        e = json.loads((ROOT / "docs/evidence/godot-gameplay-baseline.json").read_text())
        official = json.loads((ROOT / "docs/evidence/godot-official-release.json").read_text())
        for field, script in [("reproducer_sha256", "reproduce_godot_gameplay_baseline.py"),
                              ("helper_sha256", "reproduce_godot_closure.py")]:
            self.assertEqual(e[field], hashlib.sha256((ROOT / "tests" / script).read_bytes()).hexdigest())
        self.assertEqual(e["godot"], official["godot"])
        self.assertEqual(e["engine_sha256"], official["editor_sha256"])
        self.assertEqual(e["rendered_frame_time"], "NOT_RUN")
        self.assertEqual(e["physical_playtest"], "NOT_RUN")
        self.assertEqual(e["target_hardware_budget"], "NOT_ESTABLISHED")
        self.assertEqual(e["logical_tick_hz"], 60)
        self.assertEqual([group["agents"] for group in e["runs"]], [32, 128])
        total_ticks = total_rays = total_paths = misses = 0
        traces = []
        for group, blocked, moves, points in zip(e["runs"], (1872, 7031), (11484, 45780), (4205, 16645)):
            self.assertTrue(group["deterministic_counts_and_trace"])
            runs = group["repetitions"]
            self.assertEqual(len(runs), 3)
            self.assertEqual(len({r["trace_sha256"] for r in runs}), 1)
            traces.append(runs[0]["trace_sha256"])
            for r in runs:
                self.assertEqual(r["source"], official["runs"][0]["source"])
                self.assertEqual(r["agents"], group["agents"])
                self.assertEqual(r["warmup_ticks"], 60)
                self.assertEqual(r["measured_ticks"], 360)
                self.assertEqual(r["obstacles"], 42)
                self.assertEqual(r["repath_period"], 24)
                self.assertEqual(r["rays"], group["agents"] * 360)
                self.assertEqual(r["repaths"], group["agents"] * 15)
                self.assertEqual(r["blocked_rays"], blocked)
                self.assertEqual(r["actor_moves"], moves)
                self.assertEqual(r["path_points"], points)
                self.assertEqual(r["goal_ticks"], 21)
                self.assertEqual(r["final_player"], [100, 270, False])
                self.assertGreaterEqual(r["static_memory_peak_bytes"], r["static_memory_bytes"])
                for samples, stats in [("script_us", "script_stats"), ("headless_frame_interval_us", "headless_frame_interval_stats")]:
                    ordered = sorted(r[samples])
                    self.assertEqual(len(ordered), 360)
                    actual = r[stats]
                    self.assertEqual(actual["min_us"], ordered[0])
                    self.assertEqual(actual["max_us"], ordered[-1])
                    for pct in (50, 95, 99):
                        self.assertEqual(actual[f"p{pct}_us"], ordered[math.ceil(pct*len(ordered)/100)-1])
                    self.assertEqual(actual["over_60hz_tick_budget"], sum(x > 1e6/60 for x in ordered))
                misses += r["script_stats"]["over_60hz_tick_budget"]
                total_ticks += r["measured_ticks"]
                total_rays += r["rays"]
                total_paths += r["repaths"]
        self.assertNotEqual(*traces)
        self.assertEqual((total_ticks,total_rays,total_paths,misses), (2160,172800,7200,3))
