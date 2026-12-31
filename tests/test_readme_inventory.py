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
