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
        notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_bytes().decode("utf-8")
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
        notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_bytes().decode("utf-8")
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
        self.assertEqual(len(entries), 69)
        files = set()
        for item in entries:
            self.assertEqual(item["commit"], "b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5")
            self.assertEqual(item["license"], "Apache-2.0")
            self.assertIn(item["kind"], ("git-subtree", "git-file-selection"))
            self.assertTrue(item["source_only"])
            self.assertFalse(item["runtime_enabled"])
            self.assertEqual(item["isolation"], "external-process-only")
            self.assertFalse(files.intersection(item["files"]))
            files.update(item["files"])
        self.assertEqual(len(files), 1006)
        forbidden = ("world_mirror_utils/", "world_mirror_model.py", "world_play_model.py", "asset_pack.py", "scene_assets.py", "object_catalog.json", "scene_catalog.json",
                     "PyRandom.cs", "lut_iridescent.png", "vat_shaders.py",
                     "UeFluidNodes.hlsl", "UeFluid.shader", "UeVat.shader",
                     "UePost.shader", "ParityTonemap.hlsl", "ParityScreen.shader",
                     "rig_io.py", "fetch_motion.py")
        self.assertFalse([path for path in files if any(s in path for s in forbidden)])
        forwarding = {
            f"scripts/engine_install/{engine}/{action}.{ext}"
            for engine in ("three_js", "ue5", "unity")
            for action in (("create_project", "import_asset", "run", "generate_game") if engine == "unity" else ("create_project", "import_asset", "run"))
            for ext in ("cmd", "sh")
        }
        wrapper = next(item for item in entries if item["name"] == "gamefactory-3a-engine-cli-wrapper-selection")
        self.assertEqual(set(wrapper["files"]), forwarding)
        self.assertEqual(len(wrapper["excluded_files"]), 11)
        jump = next(item for item in entries if item["name"] == "gamefactory-3a-godot-vertical-jump-selection")
        self.assertEqual(set(jump["files"]), {
            "extensions/exe2code/engine_examples/godot/README.md",
            "extensions/exe2code/engine_examples/godot/vertical_jump.gd",
        })
        self.assertEqual(len(jump["excluded_files"]), 7)
        self.assertEqual({p for p in files if p.startswith(("scripts/", "extensions/", "test_data/"))}, {
            *forwarding,
            *jump["files"],
            "scripts/asset_env_setup/gen_motion/create_humanoid_glb.py",
            *{"extensions/real2sim/pipeline/" + name for name in (
                "depth_mesh.py", "depth_surface.py", "geometry.py", "geometry_adapters.py",
                "index.html", "main.js", "render.cjs", "run.py")}})
        scene = next(item for item in entries if item["name"] == "gamefactory-3a-scene-model-registry-selection")
        self.assertEqual(set(scene["files"]), {"models/__init__.py", "models/gen_3d_scene/__init__.py"})
        self.assertEqual(len(scene["excluded_files"]), 197)
        real2sim = next(item for item in entries if item["name"] == "gamefactory-3a-real2sim-geometry-source-selection")
        self.assertEqual(len(real2sim["files"]), 8)
        self.assertEqual(set(real2sim["excluded_files"]), {"extensions/real2sim/pipeline/predict.py"})
        synthetic = next(item for item in entries if item["name"] == "gamefactory-3a-synthetic-humanoid-source-selection")
        self.assertEqual(set(synthetic["files"]), {"scripts/asset_env_setup/gen_motion/create_humanoid_glb.py"})
        self.assertEqual(len(synthetic["excluded_files"]), 6)
        for entry in (scene, real2sim, synthetic):
            self.assertTrue(all(f["license_components"] == ["Apache-2.0"] for f in entry["files"].values()))
        self.assertEqual({p for p in files if "/funcs/load/" in p or "/funcs/placement/" in p}, {
            "operators/gen_3d_object/funcs/load/asset_import.py",
            "operators/gen_3d_scene/funcs/placement/glb.py",
            "operators/gen_3d_scene/funcs/placement/place_assets.py"})
        helpers = next(item for item in entries if item["name"] == "gamefactory-3a-operator-helpers-selection")
        self.assertEqual(set(helpers["files"]), {
            "operators/__init__.py", "operators/gen_3d_object/funcs/load/asset_import.py",
            "operators/gen_3d_object/metrics/__init__.py", "operators/gen_3d_scene/funcs/placement/glb.py",
            "operators/gen_3d_scene/funcs/placement/place_assets.py",
            "operators/gen_3d_scene/metrics/__init__.py", "operators/gen_motion/metrics/__init__.py",
            "operators/hf_asset.py"})
        initializers = next(item for item in entries if item["name"] == "gamefactory-3a-model-initializers-selection")
        self.assertEqual(set(initializers["files"]), {
            "models/gen_3d_object/trellis_utils/__init__.py",
            "models/gen_3d_object/trellis_utils/trellis_2_utils/__init__.py"})
        remaining = next(item for item in entries if item["name"] == "gamefactory-3a-remaining-regression-source-selection")
        self.assertEqual(len(remaining["files"]), 34)
        self.assertEqual(len(remaining["excluded_files"]), 33)
        self.assertEqual({p for p in remaining["files"] if p.endswith(".cs")}, {
            "test/vfx_test/A3Game_VFXPlayerBuilder.cs", "test/vfx_test/A3Game_VFXReviewRenderer.cs",
            "test/vfx_test/A3Game_VFXRuntimeCapture.cs", "test/vfx_test/A3Game_VFXSmoke.cs"})
        for entry in (helpers, initializers, remaining):
            self.assertTrue(all(f["license_components"] == ["Apache-2.0"] for f in entry["files"].values()))
        self.assertFalse(any(Path(p).name == "setup.py" or p.endswith((".png", ".json")) for p in helpers["files"] | initializers["files"] | remaining["files"]))
        unity = next(item for item in entries if item["name"] == "gamefactory-3a-unity-vfx-source-selection")
        self.assertIn("engine_adapters/unity3d/vfx/effect_tree/unity_project/Assets/VFXGen/Shaders/UEParity/UeParityLighting.hlsl", unity["files"])
        self.assertEqual(unity["upstream_provenance"][0]["commit"], "89f1751925f2d8dc4a4f084b688a77f406ff4470")
        self.assertEqual(unity["licenses"][-1]["sha256"], "3aa3a0f7edf62c01a23d6ba51335a23b5e7b3e367ad600c9a26421f99e02f569")
        entrypoints = next(item for item in entries if item["name"] == "gamefactory-3a-engine-entrypoints-selection")
        self.assertEqual(len(entrypoints["files"]), 27)
        for path in entrypoints["files"]:
            parts = path.split("/")
            self.assertTrue(path.endswith(".py") and (len(parts) == 2 or (len(parts) == 3 and parts[1] in ("godot", "ue5", "unity3d"))))
        dispatchers = next(item for item in entries if item["name"] == "gamefactory-3a-operator-dispatchers-selection")
        self.assertEqual(set(dispatchers["files"]), {
            f"operators/{folder}/{file}" for folder in ("gen_3d_object", "gen_3d_scene", "gen_motion")
            for file in ("__init__.py", "operator.py")
        })
        wrappers = next(item for item in entries if item["name"] == "gamefactory-3a-object-model-entrypoints-selection")
        self.assertEqual(set(wrappers["files"]), {
            f"models/gen_3d_object/{name}.py" for name in
            ("__init__", "hi3d_model", "hunyuan3d_model", "meshy_model", "rodin_model", "trellis_2_model", "tripo_model")
        })
        regressions = next(item for item in entries if item["name"] == "gamefactory-3a-regression-source-selection")
        self.assertEqual(set(regressions["files"]), {
            f"test/test_{name}.py" for name in
            ("engine_adapter_native", "engine_entrypoints", "godot_adapter",
             "browser_serving_adapters", "ue5_playtest_input", "mesh_cleanup",
             "api_3d_object", "hi3d", "hy3d", "rodin", "meshy_recovery", "tripo_recovery")
        })
        addl = next(item for item in entries if item["name"] == "gamefactory-3a-scene-audio-web-regression-selection")
        self.assertEqual(set(addl["files"]), {
            f"test/test_{name}.py" for name in
            ("3d_scene_code", "api_audio", "browser_serving_cg_video", "three_realism_world")
        })
        catalog = next(item for item in entries if item["name"] == "gamefactory-3a-asset-catalog-installer-regression-selection")
        self.assertEqual(set(catalog["files"]), {f"test/test_{name}.py" for name in ("3d_object_compose", "asset_catalog", "hf_scene_catalogue", "godot_installer")})
        trellis = next(item for item in entries if item["name"] == "gamefactory-3a-trellis2-code")
        self.assertEqual(len(trellis["upstream_provenance"]), 2)
        self.assertEqual(len(trellis["licenses"]), 3)


    def test_lifecycle_source_scopes_are_inert_and_bounded(self):
        mit = json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]
        isolated = json.loads((ROOT / "isolated-source-packages.lock.json").read_text())["packages"]
        expected = {
            "mesa-event-simulation": 2, "mesa-discrete-space-selection": 8,
            "phantom-camera-cinematic-resources": 19, "motion-canvas-flow": 15,
            "motion-canvas-threading": 12, "tweenjs-v25-source": 11,
            "godot-demo-recorder-source": 19, "opentelemetry-js-trace-api": 25,
            "opentelemetry-js-metrics-api": 5, "c2pa-rs-asset-provenance-selection": 5,
            "monomod-mod-interop": 3,
        }
        scopes = {e["name"]: e for e in mit + isolated if e["name"] in expected}
        self.assertEqual({n: len(e["files"]) for n, e in scopes.items()}, expected)
        for e in scopes.values():
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
        self.assertEqual(scopes["tweenjs-v25-source"]["commit"],
                         "eb07dd2012862269e652129230a71baa4d3608ae")
        self.assertIn("mesa/discrete_space/grid.py", scopes["mesa-discrete-space-selection"]["excluded_files"])
        c2pa = scopes["c2pa-rs-asset-provenance-selection"]
        self.assertEqual(c2pa["isolation"], "external-process-only")
        self.assertEqual(set(c2pa["files"]), {"sdk/src/assertions/" + p + ".rs" for p in
                         ("asset_reference", "asset_types", "external_reference", "asset_binding",
                          "assertion_metadata")})
        self.assertTrue({"LICENSE-MIT", "LICENSE-APACHE"} <= {x["path"] for x in c2pa["licenses"]})

    def test_animation_narrative_terrain_benchmark_scopes_are_inert(self):
        mit = json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]
        isolated = json.loads((ROOT / "isolated-source-packages.lock.json").read_text())["packages"]
        expected = {
            "gamefxai-animation-retarget-source": 11, "yarnspinner-saliency": 6,
            "yarnspinner-types": 11, "yarnspinner-markup": 6,
            "yarnspinner-control-flow-analysis": 2, "yarnspinner-compiler-visitors": 9,
            "terrain3d-tools": 5, "terrain3d-utils": 4, "godot-voxel-simple-generation": 12,
            "godot-voxel-multipass-generation": 9, "blast-lowlevel-source": 13,
            "blast-lowlevel-interface": 2, "blast-fracture-authoring-selection": 5,
            "google-benchmark-public-headers": 13, "google-benchmark-measurement-selection": 12,
        }
        scopes = {e["name"]: e for e in mit + isolated if e["name"] in expected}
        self.assertEqual({n: len(e["files"]) for n, e in scopes.items()}, expected)
        for e in scopes.values():
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
            if e["license"] != "MIT":
                self.assertEqual(e["isolation"], "external-process-only")
        blast = scopes["blast-fracture-authoring-selection"]
        self.assertEqual(blast["license"], "BSD-3-Clause")
        self.assertIn("include/extensions/authoring/NvBlastExtAuthoringCutout.h", blast["excluded_files"])
        benchmark = scopes["google-benchmark-measurement-selection"]
        self.assertEqual(benchmark["license"], "Apache-2.0")
        self.assertIn("src/complexity.cc", benchmark["excluded_files"])
        self.assertIn("src/cycleclock.h", benchmark["excluded_files"])

    def test_facial_environment_audio_and_texture_scopes_are_inert(self):
        mit = json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]
        isolated = json.loads((ROOT / "isolated-source-packages.lock.json").read_text())["packages"]
        expected = {'three-vrm-expressions-source': 14, 'three-vrm-lookat-source': 19, 'rhubarb-lipsync-core': 6, 'rhubarb-lipsync-animation': 18, 'rhubarb-lipsync-exporters': 11, 'recast-js-core-source': 17, 'recast-js-generators-source': 8, 'recast-js-three-source': 10, 'rvo2-crowd-simulation-selection': 16, 'tca-weather-scripts': 40, 'tca-weather-weather': 6, 'tca-weather-precipitation': 4, 'tca-weather-seasons': 2, 'resonance-audio-api': 4, 'resonance-audio-graph': 47, 'resonance-audio-config': 3, 'jfxr-sfx-parameter-selection': 4, 'directxtex-ddstextureloader': 6, 'directxtex-wictextureloader': 6, 'basis-universal-dotnet-texture-files': 6, 'basis-universal-rust-texture-files': 5, 'filament-ibl-headers': 6, 'filament-cmgen-baking-source': 3, 'filament-fog-material-source': 3, 'filament-cubemap-source-selection': 3}
        scopes = {e["name"]: e for e in mit + isolated if e["name"] in expected}
        self.assertEqual({n: len(e["files"]) for n, e in scopes.items()}, expected)
        for e in scopes.values():
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
            if e["license"] != "MIT":
                self.assertEqual(e["isolation"], "external-process-only")
        self.assertEqual(set(scopes["rvo2-crowd-simulation-selection"]["excluded_files"]), {"src/RVO.h"})
        self.assertEqual(set(scopes["jfxr-sfx-parameter-selection"]["excluded_files"]),
                         {"lib/src/synth.js", "lib/src/random.js"})
        self.assertEqual(set(scopes["filament-cubemap-source-selection"]["excluded_files"]),
                         {"libs/ibl/src/CubemapIBL.cpp", "libs/ibl/src/CubemapSH.cpp",
                          "libs/ibl/src/CubemapUtils.cpp"})
        self.assertIn("rust/LICENSE", {x["path"] for x in scopes["basis-universal-rust-texture-files"]["licenses"]})

    def test_selected_tree_requires_complete_partition_and_exclusions(self):
        from pipelines.audit_licenses import selection_matches_tree
        lock = json.loads((ROOT / "isolated-source-packages.lock.json").read_text())
        selections = [entry for entry in lock["packages"] if entry["kind"] == "git-file-selection"]
        self.assertEqual(len(selections), 33)
        for entry in selections:
            self.assertTrue(selection_matches_tree(entry))
            altered = copy.deepcopy(entry)
            path = next(iter(altered["excluded_files"]))
            del altered["excluded_files"][path]
            self.assertFalse(selection_matches_tree(altered))
            altered = copy.deepcopy(entry)
            altered["excluded_files"][path]["reason"] = ""
            self.assertFalse(selection_matches_tree(altered))
            altered = copy.deepcopy(entry)
            altered["excluded_files"][path]["git_blob"] = "0" * 40
            self.assertFalse(selection_matches_tree(altered))
            altered = copy.deepcopy(entry)
            altered["files"][path] = altered["excluded_files"][path]
            self.assertFalse(selection_matches_tree(altered))

    def test_pixelorama_scopes_are_inert_and_disjoint(self):
        lock = json.loads((ROOT / "source-packages.lock.json").read_text())
        packages = [e for e in lock["packages"] if e["repository"] == "https://github.com/Orama-Interactive/Pixelorama"]
        expected = {
            "addons/gdgifexporter": 24, "src/Palette": 15, "src/Classes/Cels": 12,
            "src/Classes/Layers": 12, "src/Tools/UtilityTools": 21, "src/Tools/3DTools": 3,
            "src/UI/Timeline": 54, "src/UI/Canvas": 51, "src/UI/CanvasPreviewContainer": 3,
            "src/UI/PerspectiveEditor": 12, "src/UI/ReferenceImages": 10,
            "src/UI/Recorder": 3, "src/UI/ColorPickers": 3,
            "src/UI/Nodes": 38, "src/UI/Buttons": 12,
            "src/UI/GlobalToolOptions": 5, "src/UI/ToolsPanel": 4,
            "src/UI/Dialogs/ImageEffects": 61, "src/UI/Dialogs/HelperScripts": 4,
            "src/Shaders/Effects/Rotation": 10, "src/Preferences": 11, "src/UI/TopMenuContainer": 7,
        }
        self.assertEqual({e["source_path"]: len(e["files"]) for e in packages}, expected)
        self.assertEqual(len(packages), len(expected))
        timeline = next(e for e in packages if e["source_path"] == "src/UI/Timeline")
        self.assertEqual(len(timeline["upstream_provenance"]), 2)
        self.assertEqual(len(timeline["licenses"]), 3)
        nodes = next(e for e in packages if e["source_path"] == "src/UI/Nodes")
        self.assertEqual(len(nodes["licenses"]), 3)
        self.assertEqual({p["commit"] for p in nodes["upstream_provenance"]}, {"7f3b8f0e6c63dc924ee6a2923574c01c0c3437d0", "5dbd41da982dec4a165fc7da36a6977a3d917f42"})
        helpers = next(e for e in packages if e["source_path"] == "src/UI/Dialogs/HelperScripts")
        self.assertEqual(len(helpers["licenses"]), 2)
        self.assertEqual(helpers["upstream_provenance"][0]["commit"], "fd2b423497a377937dbc988e309cc95afd1436ca")
        rotation = next(e for e in packages if e["source_path"] == "src/Shaders/Effects/Rotation")
        self.assertEqual(len(rotation["licenses"]), 4)
        self.assertEqual({p["commit"] for p in rotation["upstream_provenance"]}, {"5dfee6e89cd955dd01dccfe70c9979f9b55bb1bf", "43671bc6eb921e013b19ea74effecc3368fbd58c"})
        files = set()
        for e in packages:
            self.assertEqual(e["license"], "MIT")
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
            self.assertEqual(e["commit"], "f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa")
            self.assertFalse(files.intersection(e["files"]))
            files.update(e["files"])
        self.assertFalse(any(p.startswith(("src/Tools/DesignTools/", "src/Tools/SelectionTools/")) for p in files))

    def test_readme_inventory_matches_current_registry(self):
        manifest = json.loads((ROOT / "manifest.json").read_text())
        mit = json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]
        isolated = json.loads((ROOT / "isolated-source-packages.lock.json").read_text())["packages"]
        gamefactory = [e for e in isolated if e["name"].startswith("gamefactory-3a-")]
        kokoro = [e for e in isolated if e["name"].startswith("kokoro-")]
        chatterbox = [e for e in isolated if e["name"].startswith("chatterbox-")]
        sonic = [e for e in isolated if e["name"].startswith("sonic-rift-")]
        khronos = [e for e in isolated if e["name"].startswith("khronos-")]
        libfluid = [e for e in isolated if e["name"].startswith("libfluid-")]
        mit_links = sum(e["license"] == "MIT" for e in manifest["submodules"])
        apache_links = sum(e["license"] == "Apache-2.0" for e in manifest["submodules"])
        unique_files = len({path for e in gamefactory for path in e["files"]})
        expected = (f"{mit_links} MIT Gitlinks in `external/`, {apache_links} isolated Apache-2.0 Gitlinks, "
                    f"{len(mit)} scoped MIT source/package references, and {sum(e['license'] == 'Apache-2.0' for e in isolated)} isolated Apache-2.0 source references: "
                    f"{sum(map(len, (kokoro, chatterbox, sonic, khronos, libfluid, gamefactory)))} earlier scopes "
                    f"({len(kokoro)} Kokoro, {len(chatterbox)} Chatterbox, {len(sonic)} Sonic Rift, {len(khronos)} Khronos shader, {len(libfluid)} libfluid and {len(gamefactory)} GameFactory-3A scopes covering {unique_files} unique GameFactory files)")
        readme = (ROOT / "README.md").read_text()
        self.assertIn(expected, readme, "Update the README inventory alongside any source admission")

    def test_independent_alternatives_remain_inert_and_bounded(self):
        mit = json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]
        isolated = json.loads((ROOT / "isolated-source-packages.lock.json").read_text())["packages"]
        radix = [e for e in mit if e["repository"] == "https://github.com/radix-ui/primitives"]
        self.assertEqual({e["source_path"]: len(e["files"]) for e in radix},
                         {"packages/react/label/src": 3, "packages/react/select/src": 3})
        shader = next(e for e in isolated if e["name"] == "khronos-pbr-neutral-shader-selection")
        self.assertEqual(set(shader["files"]), {"PBR_Neutral/pbrNeutral.glsl"})
        self.assertEqual(set(shader["excluded_files"]), {
            "PBR_Neutral/README.md", "PBR_Neutral/config.ocio",
            "PBR_Neutral/lut-writer.mjs", "PBR_Neutral/pbrNeutral.cube"})
        self.assertEqual(shader["isolation"], "external-process-only")
        for entry in radix + [shader]:
            self.assertTrue(entry["source_only"])
            self.assertFalse(entry["runtime_enabled"])

    def test_targeted_vfx_and_geometry_alternatives_are_complete_and_inert(self):
        entries = {e["name"]: e for e in json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]}
        expected = {"jscad-expansions-source": 17, "vatbaker-unity-shader-source": 6,
                    "godot-screen-effects-source": 22, "webgpu-sph-simulation-source": 2,
                    "seb-fluid-unity-2d-compute-source": 6}
        for name, count in expected.items():
            e = entries[name]
            self.assertEqual(e["kind"], "git-subtree")
            self.assertEqual(e["license"], "MIT")
            self.assertEqual(len(e["files"]), count)
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
        self.assertEqual(len(entries["jscad-expansions-source"]["upstream_provenance"]), 2)
        self.assertEqual(len(entries["webgpu-sph-simulation-source"]["upstream_provenance"]), 1)
        self.assertFalse(any("fxaa" in p.lower() for name in expected for p in entries[name]["files"]))

    def test_waterball_and_libfluid_have_strict_boundaries(self):
        mit = {e["name"]: e for e in json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]}
        isolated = {e["name"]: e for e in json.loads((ROOT / "isolated-source-packages.lock.json").read_text())["packages"]}
        w = mit["waterball-mls-mpm-source"]
        self.assertEqual((w["kind"], w["license"], w["source_path"], len(w["files"])),
                         ("git-subtree", "MIT", "mls-mpm", 8))
        self.assertEqual(len(w["licenses"]), 2)
        self.assertEqual(len(w["upstream_provenance"]), 1)
        for name, paths, exclusions in [
            ("libfluid-mac-grid-source-selection", {"src/mac_grid.cpp", "src/simulation.cpp"}, 16),
            ("libfluid-mac-grid-header-selection", {"include/fluid/mac_grid.h", "include/fluid/data_structures/grid.h", "include/fluid/simulation.h", "include/fluid/data_structures/source.h", "include/fluid/data_structures/space_hashing.h"}, 27),
        ]:
            e = isolated[name]
            self.assertEqual((e["kind"], e["license"], e["isolation"]),
                             ("git-file-selection", "Apache-2.0", "external-process-only"))
            self.assertEqual(set(e["files"]), paths)
            self.assertEqual(len(e["excluded_files"]), exclusions)
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
        self.assertTrue(w["source_only"])
        self.assertFalse(w["runtime_enabled"])
        self.assertFalse(any(e["repository"] == "https://github.com/jamportz/Trinity" for e in mit.values()))
        blub = [e for e in mit.values() if e["repository"] == "https://github.com/Wumpf/blub"]
        self.assertEqual(len(blub), 1)
        self.assertEqual(set(blub[0]["files"]), {"shader/voxelize/conservative_hull.vert", "shader/voxelize/conservative_hull.frag"})
        self.assertTrue(blub[0]["source_only"])
        self.assertFalse(blub[0]["runtime_enabled"])
        solver = isolated["libfluid-mac-grid-source-selection"]
        self.assertEqual(len(solver["upstream_provenance"]), 1)
        self.assertEqual(len(solver["licenses"]), 2)
        self.assertIn("src/pressure_solver.cpp", solver["excluded_files"])
        self.assertIn("src/mesher.cpp", solver["excluded_files"])

    def test_independent_3d_fluid_scopes_exclude_fxaa_and_runtime(self):
        entries = {e["name"]: e for e in json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]}
        expected = {
            "seb-fluid-unity-3d-compute-source": ("Assets/Scripts/Sim 3D/Compute", 6),
            "harri665-mpm-opengl-shaders": ("gl/shaders", 6),
            "harri665-mpm-webgpu-shaders": ("webgpu/shaders", 6),
        }
        for name, (path, count) in expected.items():
            entry = entries[name]
            self.assertEqual((entry["kind"], entry["license"]), ("git-subtree", "MIT"))
            self.assertEqual(entry["source_path"], path)
            self.assertEqual(len(entry["files"]), count)
            self.assertTrue(entry["source_only"])
            self.assertFalse(entry["runtime_enabled"])
            self.assertNotIn("excluded_files", entry)
            self.assertTrue(all(p.startswith(path + "/") and "fxaa" not in p.lower()
                                for p in entry["files"]))
        self.assertFalse(any(e["repository"] == "https://github.com/mitsuhiko/webgl-meincraft"
                             for e in entries.values()))
        self.assertFalse(any("fxaa" in p.lower() for e in entries.values()
                             if e["repository"] == "https://github.com/jeantimex/fluid"
                             for p in e["files"]))

    def test_cad_print_and_fluid_alternatives_are_bounded(self):
        entries = {e["name"]: e for e in json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]}
        expected = {
            "smclib-statistical-tolerance-source": ("src/smclib", 4),
            "kiri-moto-print-configuration-source": ("src/kiri/app/conf", 4),
            "jeantimex-fluid-webgpu-2d-sph-shaders": ("src/sph/2d/webgpu/shaders", 11),
        }
        for name, (path, count) in expected.items():
            entry = entries[name]
            self.assertEqual((entry["kind"], entry["license"]), ("git-subtree", "MIT"))
            self.assertEqual(entry["source_path"], path)
            self.assertEqual(len(entry["files"]), count)
            self.assertTrue(entry["source_only"])
            self.assertFalse(entry["runtime_enabled"])
            self.assertTrue(all(p.startswith(path + "/") for p in entry["files"]))
            self.assertNotIn("excluded_files", entry)
        fluid = entries["jeantimex-fluid-webgpu-2d-sph-shaders"]
        self.assertEqual(len(fluid["upstream_provenance"]), 2)
        self.assertTrue(all(p.endswith(".wgsl") and "fxaa" not in p.lower()
                            for p in fluid["files"]))
        self.assertFalse(any(e["repository"] == "https://github.com/dli/fluid"
                             for e in entries.values()))

    def test_sculta_additional_scopes_are_complete_and_inert(self):
        packages = json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]
        entries = {e["source_path"]: e for e in packages if e["name"].startswith("sculta-")}
        for path, count in {"crates/sculta-fem": 4, "crates/sculta-sheet": 4,
                            "crates/sculta-server/src": 1, "examples/goal-planner": 4,
                            "examples/rigid-stack": 10, "crates/sculta-print/tests": 4}.items():
            entry = entries[path]
            self.assertEqual(len(entry["files"]), count)
            self.assertEqual(entry["kind"], "git-subtree")
            self.assertEqual(entry["license"], "MIT")
            self.assertTrue(entry["source_only"])
            self.assertFalse(entry["runtime_enabled"])
            self.assertNotIn("excluded_files", entry)
        self.assertFalse(any(p.startswith(("crates/sculta-cad/", "crates/sculta-print/src/",
                                          "crates/sculta-core/tests/"))
                             for entry in entries.values() for p in entry["files"]))

    def test_vecto_styles_preserves_exact_derivative_notices_and_holds_ui(self):
        entries = [e for e in json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]
                   if e["name"].startswith("vecto3d-")]
        style = next(e for e in entries if e["name"] == "vecto3d-styles-source")
        self.assertEqual(set(style["files"]), {"styles/globals.css"})
        self.assertEqual({x["sha256"] for x in style["licenses"]}, {
            "01666cedc967aee6b150d92305aec3007a107729210b85c288f086bfda16f1e4",
            "1564074e13439397221ffd522e2e504d56561994a23d371aa5e3ad43e4f5423f",
            "0147b84235ed916b8b4e89c1f80655351c5afe7d211b629be61f553a227b34ba",
        })
        self.assertEqual({x["commit"] for x in style["upstream_provenance"]}, {
            "84ec2f60790781ec7daaa72b54dc588bef207a20",
            "36c1270d6bd2c0b46104db9cd95402d81fbd5ffc",
        })
        self.assertFalse(any(path.startswith("components/ui/") for e in entries for path in e["files"]))
        self.assertFalse(style["runtime_enabled"])

    def test_ludo_vecto_references_are_inert_and_referral_synchronized(self):
        packages = json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]
        for prefix, expected in (
            ("ludo-cli-", {"skills/ludo": 1, "spec": 1}),
            ("vecto3d-", {"lib": 13, "components/controls": 5, "components/edit": 7,
                         "components/previews": 6, "components/forms": 2, "hooks": 3,
                         "app/edit": 1, "components/layouts": 3, "components/modals": 1, "styles": 1}),
        ):
            entries = [e for e in packages if e["name"].startswith(prefix)]
            self.assertEqual({e["source_path"]: len(e["files"]) for e in entries}, expected)
            self.assertEqual(len(entries), len(expected))
            for entry in entries:
                self.assertTrue(entry["source_only"])
                self.assertFalse(entry["runtime_enabled"])
                self.assertEqual(entry["license"], "MIT")
        guide = (ROOT / "docs/EXTERNAL_REFERRALS.md").read_text()
        readme = (ROOT / "README.md").read_text()
        for url in ("https://github.com/Ludo-AI/ludo-cli", "https://github.com/lakshaybhushan/vecto3d"):
            self.assertIn(url, guide)
            self.assertIn(url, readme)


    def test_rift_and_chatterbox_boundaries(self):
        from pipelines.audit_licenses import selection_matches_tree
        manifest = json.loads((ROOT / "manifest.json").read_text())
        lock = json.loads((ROOT / "isolated-source-packages.lock.json").read_text())
        ch = next(e for e in lock["packages"] if e["name"] == "chatterbox-python-source-selection")
        s3gen = "./src/chatterbox/models/s3gen/"
        self.assertEqual({p for p in ch["files"] if p.startswith(s3gen)}, {s3gen + path for path in (
            "decoder.py", "f0_predictor.py", "flow.py", "flow_matching.py",
            "utils/class_utils.py", "utils/mask.py", "transformer/attention.py",
            "transformer/convolution.py", "transformer/encoder_layer.py",
            "transformer/activation.py", "transformer/embedding.py",
            "transformer/subsampling.py", "transformer/upsample_encoder.py",
            "hifigan.py", "xvector.py", "matcha/decoder.py", "matcha/flow_matching.py",
            "matcha/text_encoder.py", "matcha/transformer.py",
            "__init__.py", "configs.py", "const.py", "s3gen.py", "transformer/__init__.py",
            "transformer/positionwise_feed_forward.py", "utils/intmeanflow.py", "utils/mel.py")})
        self.assertEqual(ch["kind"], "git-file-selection")
        self.assertEqual(ch["source_path"], ".")
        self.assertEqual(ch["tree_sha"], "7b6013834d352fbb2b16ec1978e51398914b8fa7")
        self.assertEqual(len(ch["files"]), 44)
        self.assertEqual(len(ch["excluded_files"]), 24)
        self.assertTrue(selection_matches_tree(ch))
        partition = copy.deepcopy(ch)
        partition["files"][s3gen + "const.py"]["git_blob"] = "0" * 40
        self.assertFalse(selection_matches_tree(partition))
        newcomers = {
            "./src/chatterbox/" + path for path in (
                "__init__.py", "finetune.py", "models/__init__.py", "models/utils.py",
                "mtl_tts.py", "tts.py", "tts_turbo.py", "vc.py")
        } | {"./" + path for path in (
            "example_for_mac.py", "example_tts.py", "example_tts_nano.py", "example_tts_turbo.py",
            "example_vc.py", "gradio_tts_app.py", "gradio_tts_turbo_app.py", "gradio_vc_app.py",
            "multilingual_app.py")}
        self.assertEqual({p for p in ch["files"] if not p.startswith(s3gen)}, newcomers)
        for path in newcomers:
            self.assertEqual(ch["files"][path]["license_components"], ["MIT"])
        mit = json.loads((ROOT / "source-packages.lock.json").read_text())["packages"]
        cm = [e for e in mit if e["name"].startswith("chatterbox-")]
        self.assertEqual(len(cm), 5)
        test = next(e for e in cm if e["name"] == "chatterbox-finetune-test-source")
        self.assertEqual(set(test["files"]), {"tests/test_finetune.py"})
        self.assertEqual(test["tree_sha"], "8b6214e841a0efcaa83a0284cf749771237c5aa4")
        self.assertTrue(all(e["source_only"] and not e["runtime_enabled"] and e["license"] == "MIT" for e in cm))
        other = {"./" + p for e in cm for p in e["files"]}
        self.assertEqual(len(other), 17)
        self.assertFalse(other & set(ch["files"]))
        self.assertEqual({p for p in ch["excluded_files"] if p.endswith(".py")}, other)
        for e in cm:
            for path, item in e["files"].items():
                self.assertEqual(ch["excluded_files"]["./" + path]["git_blob"], item["git_blob"])
        self.assertEqual(len(other | set(ch["files"])), 61)
        self.assertEqual(set(ch["excluded_files"]) - other, {
            "./.github/workflows/install_check.yml", "./.gitignore", "./Chatterbox-Multilingual.png",
            "./Chatterbox-Turbo.jpg", "./LICENSE", "./README.md", "./pyproject.toml"})
        self.assertEqual(len(ch["upstream_provenance"][0]["files"]), 18)
        self.assertEqual({(p["repository"], p["commit"]): len(p["files"]) for p in ch["upstream_provenance"]},
                         {("https://github.com/FunAudioLLM/CosyVoice", "b6c5f9dfd2253c591969c8b13d72a6586e18de72"): 18,
                          ("https://github.com/wenet-e2e/wenet", "d2c41cb34258b4e696bc3e87f88b20ee76e4bae8"): 7,
                          ("https://github.com/espnet/espnet", "5410797ebc8c4db040a3c0e23eb47051ababe684"): 9,
                          ("https://github.com/espnet/espnet", "4aa87ea8f4b51bad6655b79d56264975df499aa1"): 2,
                          ("https://github.com/EdwardDixon/snake", "3d3cc95b82c43a885501720f87e4698f50965d99"): 1,
                          ("https://github.com/NVIDIA/BigVGAN", "c79aa203b409e1fd52842552f09672189aaaa839"): 3,
                          ("https://github.com/openai/whisper", "e58f28804528831904c3b6f2c0e473f346223433"): 1,
                          ("https://github.com/jik876/hifi-gan", "4769534d45265d52a904b850da5a622601885777"): 3,
                          ("https://github.com/kan-bayashi/ParallelWaveGAN", "22f097e14d02be8fc77bad1ac1cf9943424a08ae"): 3,
                          ("https://github.com/alibaba-damo-academy/FunASR", "ab2148ec182db2b5d18d38f2dd690922d2cf56b8"): 3,
                          ("https://github.com/alibaba-damo-academy/3D-Speaker", "776734858f8d338fbcde7909df32f384e37b3a1a"): 2,
                          ("https://github.com/shivammehta25/Matcha-TTS", "256adc55d3219053d2d086db3f9bd9a4bde96fb1"): 5,
                          ("https://github.com/jaywalnut310/glow-tts", "13e997689d643410f5d9f1f9a73877ae85e19bc2"): 4,
                          ("https://github.com/labmlai/annotated_deep_learning_paper_implementations", "a0679ecd90b41b8e012995a6bdf095edae590b17"): 1,
                          ("https://github.com/huggingface/diffusers", "7f551e29ff4ad05615cb38530a8940811f9e5936"): 1,
                          ("https://github.com/Lightning-AI/litgpt", "74b8df0c3f07fc31d9d1a49e870a1f7955329ad8"): 1,
                          ("https://github.com/mistralai/mistral-src", "b46d6de2ee5ba5a9dc6f8ecac2a8a38251377929"): 1})
        self.assertEqual(len(ch["licenses"]), 32)
        for path in ("hifigan.py", "xvector.py", "matcha/transformer.py", "configs.py", "utils/mel.py"):
            self.assertEqual(set(ch["files"][s3gen + path]["license_components"]), {"MIT", "Apache-2.0"})
        for path in ("matcha/decoder.py", "matcha/flow_matching.py", "matcha/text_encoder.py", "__init__.py", "const.py", "transformer/__init__.py", "utils/intmeanflow.py"):
            self.assertEqual(ch["files"][s3gen + path]["license_components"], ["MIT"])
        for path in ("s3gen.py", "transformer/positionwise_feed_forward.py"):
            self.assertEqual(ch["files"][s3gen + path]["license_components"], ["Apache-2.0"])
        self.assertEqual(ch["upstream_provenance"][0]["commit"], "b6c5f9dfd2253c591969c8b13d72a6586e18de72")
        sonic = [e for e in lock["packages"] if e["name"].startswith("sonic-rift-")]
        self.assertEqual({e["source_path"]: len(e["files"]) for e in sonic},
                         {"this_voice_thing/core/soundscape": 6, "this_voice_thing/engines": 13,
                          "this_voice_thing/integrations": 1})
        for e in sonic + [ch]:
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
            self.assertEqual(e["license"], "Apache-2.0")
        ludo = next(e for e in manifest["submodules"] if e["name"] == "ludo-cli")
        self.assertTrue(ludo["source_only"])
        self.assertEqual(ludo["commit"], "fbe6961f592826e3e61685a24568fbdaf58ee3cb")
        self.assertFalse(any(e["name"] == "optic-rift" for e in manifest["submodules"]))
        for url in ("https://github.com/Knapp-Kevin/sonic-rift", "https://github.com/Knapp-Kevin/optic-rift"):
            self.assertIn(url, (ROOT / "README.md").read_text())
            self.assertIn(url, (ROOT / "docs/EXTERNAL_REFERRALS.md").read_text())

    def test_resource2skill_blender_domain_inert(self):
        lock = json.loads((ROOT / "source-packages.lock.json").read_text())
        scope = next(e for e in lock["packages"] if e["name"] == "resource2skill-blender-domain")
        self.assertEqual(scope["commit"], "1d562f932f65a7fe7ecfc40f946ad97b4b4dc866")
        self.assertEqual(scope["tree_sha"], "e9083ba0f63b6a9d1bc227c69e9a89b117588a39")
        self.assertEqual(len(scope["files"]), 11)
        self.assertTrue(all(p.startswith("domains/blender/") for p in scope["files"]))
        self.assertEqual(scope["license"], "MIT")
        self.assertTrue(scope["source_only"])
        self.assertFalse(scope["runtime_enabled"])
        self.assertIn(f"{len(lock['packages'])} scoped MIT source/package references", (ROOT / "README.md").read_text())

    def test_targeted_discovery_source_locks(self):
        lock = json.loads((ROOT / "source-packages.lock.json").read_text())
        expected = {"ink-narrative-runtime-source": 35, "ldtk-level-definition-source": 7,
                    "skillz-character-motivation-interview": 7, "skillz-narrative-scene-gap-audit": 7,
                    "skillz-first-run-experience-validator": 7}
        scopes = {e["name"]: e for e in lock["packages"] if e["name"] in expected}
        self.assertEqual({name: len(e["files"]) for name, e in scopes.items()}, expected)
        for e in scopes.values():
            self.assertEqual(e["license"], "MIT")
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
        self.assertIn(f"{len(lock['packages'])} scoped MIT source/package references", (ROOT / "README.md").read_text())

    def test_five_layer_source_locks(self):
        lock = json.loads((ROOT / "source-packages.lock.json").read_text())
        expected = {
            "ozz-current-animation-headers": 15, "ozz-080-animation-source": 8,
            "ozz-080-animation-headers": 6, "jolt-rigid-body-source": 26,
            "jolt-character-controller-source": 7, "jolt-broadphase-source": 14,
            "llamacpp-simple-chat-reference": 3, "llamacpp-grammar-reference": 9,
            "easystar-grid-navigation-source": 3, "gltf-transform-asset-io": 8,
            "gltf-transform-asset-properties": 20, "gltf-transform-meshopt-wrapper": 5,
            "gltf-transform-mesh-quantization": 2, "gltf-transform-mesh-instancing": 3,
        }
        scopes = {e["name"]: e for e in lock["packages"] if e["name"] in expected}
        self.assertEqual({name: len(e["files"]) for name, e in scopes.items()}, expected)
        for e in scopes.values():
            self.assertEqual(e["license"], "MIT")
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
        self.assertEqual(scopes["ozz-080-animation-source"]["commit"], scopes["ozz-080-animation-headers"]["commit"])
        self.assertNotEqual(scopes["ozz-current-animation-headers"]["commit"], scopes["ozz-080-animation-source"]["commit"])
        self.assertIn(f"{len(lock['packages'])} scoped MIT source/package references", (ROOT / "README.md").read_text())

    def test_four_layer_source_locks(self):
        lock = json.loads((ROOT / "source-packages.lock.json").read_text())
        expected = {'beehave-behavior-nodes': 58, 'limboai-behavior-tasks': 88, 'behaviortree-cpp-source-controls': 13, 'behaviortree-cpp-source-decorators': 7, 'behaviortree-cpp-header-controls': 13, 'behaviortree-cpp-header-decorators': 14, 'fastnoise-lite-cpp': 2, 'fastnoise-lite-csharp': 2, 'fastnoise-lite-c': 2, 'fastnoise-lite-java': 2, 'fastnoise-lite-glsl': 2, 'fastnoise-lite-hlsl': 2, 'fastnoise-lite-rust': 1, 'fastnoise-lite-javascript': 1, 'fastnoise-lite-haxe': 2, 'debroglie-wfc': 13, 'debroglie-topo': 15, 'debroglie-models': 8, 'colyseus-input': 3, 'colyseus-rooms': 3, 'colyseus-matchmaker': 6, 'colyseus-serializer': 3, 'colyseus-ws-transport': 3, 'colyseus-testing': 3, 'colyseus-loadtest': 1, 'colyseus-shared-types': 2, 'colyseus-schema-encoder': 15, 'colyseus-schema-decoder': 7, 'colyseus-schema-types': 12, 'enet-network-headers': 9, 'gdunit4-execution': 16, 'gdunit4-runners': 6, 'gdunit4-discovery': 5, 'gdunit4-parameters': 6, 'gdunit4-fuzzers': 7, 'gdunit4-asserts': 22, 'gut-cli': 6, 'gut-double-templates': 5}
        scopes = {e["name"]: e for e in lock["packages"] if e["name"] in expected}
        self.assertEqual({name: len(e["files"]) for name, e in scopes.items()}, expected)
        for e in scopes.values():
            self.assertEqual(e["license"], "MIT")
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
        self.assertNotIn("colyseus-schema-encoding", {e["name"] for e in lock["packages"]})
        self.assertIn(f"{len(lock['packages'])} scoped MIT source/package references", (ROOT / "README.md").read_text())

    def test_six_layer_source_locks(self):
        paths = ["source-packages.lock.json", "isolated-source-packages.lock.json"]
        scopes = {e["name"]: e for p in paths for e in json.loads((ROOT / p).read_text())["packages"]}
        expected = {'quest-manager-runtime': (2, 'MIT'), 'quest-manager-debugger': (4, 'MIT'), 'ggs-attributes-and-abilities-nodes': (5, 'MIT'), 'ggs-attributes-and-abilities-objects': (2, 'MIT'), 'ggs-attributes-and-abilities-resources': (7, 'MIT'), 'ggs-attributes-and-abilities-test': (2, 'MIT'), 'ggs-attributes-and-abilities-debug': (2, 'MIT'), 'ggs-attributes-and-abilities-inspector': (8, 'MIT'), 'ggs-inventory-system-nodes': (9, 'MIT'), 'ggs-inventory-system-objects': (1, 'MIT'), 'ggs-inventory-system-resources': (4, 'MIT'), 'ggs-inventory-system-test': (7, 'MIT'), 'expressobits-inventory-base': (18, 'MIT'), 'expressobits-inventory-constraints': (4, 'MIT'), 'expressobits-inventory-core': (10, 'MIT'), 'expressobits-inventory-craft': (2, 'MIT'), 'butler-validate': (1, 'MIT'), 'butler-mkzip': (1, 'MIT'), 'butler-verify': (1, 'MIT'), 'butler-repack': (1, 'MIT'), 'webgl-noise-shader-source': (13, 'MIT'), 'materialx-core-source': (36, 'Apache-2.0'), 'fluent-bundle-source': (9, 'Apache-2.0'), 'fluent-syntax-source': (7, 'Apache-2.0'), 'accesskit-schema-source': (2, 'Apache-2.0'), 'tracery-grammar-source': (10, 'Apache-2.0')}
        for name, (count, license_id) in expected.items():
            e = scopes[name]
            self.assertEqual(len(e["files"]), count)
            self.assertEqual(e["license"], license_id)
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
        self.assertEqual(len(scopes["tracery-grammar-source"]["excluded_files"]), 3)

    def test_player_experience_source_locks(self):
        paths = ["source-packages.lock.json", "isolated-source-packages.lock.json"]
        scopes = {e["name"]: e for p in paths for e in json.loads((ROOT / p).read_text())["packages"]}
        expected = {'maaack-input-remapping-nodes': (44, 'MIT'), 'savekit-persistence-source': (27, 'MIT'), 'free-tex-packer-filters': (4, 'MIT'), 'free-tex-packer-math': (1, 'MIT'), 'free-tex-packer-utils': (4, 'MIT'), 'rect-packer-skyline-source': (5, 'MIT'), 'pixijs-sound-htmlaudio': (4, 'MIT'), 'pixijs-sound-interfaces': (4, 'MIT'), 'pixijs-sound-utils': (6, 'MIT'), 'pixijs-sound-webaudio': (8, 'MIT'), 'yoga-layout-core': (104, 'MIT'), 'gltf-validator-base': (17, 'Apache-2.0'), 'gltf-validator-data-access': (3, 'Apache-2.0'), 'gltf-validator-ext': (23, 'Apache-2.0'), 'gltf-asset-auditor-source-selection': (18, 'Apache-2.0'), 'tracy-instrumentation-headers': (11, 'BSD-3-Clause')}
        for name, (count, license_id) in expected.items():
            e = scopes[name]
            self.assertEqual(len(e["files"]), count)
            self.assertEqual(e["license"], license_id)
            self.assertTrue(e["source_only"])
            self.assertFalse(e["runtime_enabled"])
        self.assertEqual(len(scopes["gltf-asset-auditor-source-selection"]["excluded_files"]), 8)

    def test_north_star_notice_bytes_and_inert_scopes(self):
        manifest = json.loads((ROOT / "manifest.json").read_text())
        notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_bytes().decode("utf-8")
        self.assertEqual(audit_source_package_lock(ROOT, manifest, notices), [])
        errors = audit_source_package_lock(ROOT, manifest, notices.replace("\r\n", "\n"))
        self.assertFalse(any("harmony-public-patching-source" in err for err in errors))
        self.assertTrue(any("univrm-runtime-control-rig" in err for err in errors))
        names = {"harmony-public-patching-source", "harmonyx-patching-interface-source",
                 "univrm-runtime-control-rig", "phantom-camera-core-source",
                 "phantom-camera-host-source", "phantom-camera-managers-source",
                 "tonejs-oscillator-source", "tonejs-envelope-source"}
        scopes = [e for e in json.loads((ROOT / "source-packages.lock.json").read_text())["packages"] if e["name"] in names]
        self.assertEqual({e["name"] for e in scopes}, names)
        self.assertTrue(all(e["source_only"] and not e["runtime_enabled"] and e["license"] == "MIT" for e in scopes))
        self.assertEqual(82, sum(len(e["files"]) for e in scopes))
        self.assertIn("THIRD_PARTY_NOTICES.md -text", (ROOT / ".gitattributes").read_text())
