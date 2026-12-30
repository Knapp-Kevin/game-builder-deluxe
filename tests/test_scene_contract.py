import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import MagicMock, patch

from pipelines.scene_contract import Plan, snapshot
from pipelines.configure_mcp import bindings

ROOT=Path(__file__).resolve().parents[1]
MANIFEST=json.loads((ROOT/"manifest.json").read_text())
CUBE={"id":"box","kind":"cube","position_mm":[1000,-2000,3000],"scale_milli":[1000,2000,3000]}
SPHERE={**CUBE,"id":"ball","kind":"sphere"}
TRANSFORM={"id":"box","position_mm":[4000,5000,-6000],"scale_milli":[2000,1000,500]}


def request(name,args,ident):
    return {"jsonrpc":"2.0","id":ident,"method":"tools/call","params":{"name":name,"arguments":args}}


def execute(config, ops):
    msgs=[request(name,args,i) for i,(name,args) in enumerate(ops)]
    p=subprocess.run([config["command"],*config["args"]],input="\n".join(map(json.dumps,msgs))+"\n",
                     capture_output=True,text=True,check=True,timeout=15)
    results=[json.loads(x)["result"] for x in p.stdout.splitlines()]
    return [(r["isError"],json.loads(r["content"][0]["text"])) for r in results]


OPS=[("scene_list",{}),("scene_spawn",CUBE),("scene_spawn",SPHERE),("scene_transform",TRANSFORM),
     ("scene_spawn",CUBE),("scene_delete",{"id":"absent"}),("scene_list",{}),("scene_delete",{"id":"ball"}),("scene_list",{})]


class SceneTests(unittest.TestCase):
    def test_validation_and_capacity(self):
        plan=Plan()
        for invalid in [{**CUBE,"id":"../x"},{**CUBE,"position_mm":[True,0,0]},{**CUBE,"scale_milli":[0,1,1]},{**CUBE,"kind":"custom"}]:
            with self.assertRaises(ValueError):
                plan.call("scene_spawn",invalid)
        for i in range(16):
            plan.call("scene_spawn",{**CUBE,"id":f"a{i}"})
        with self.assertRaises(ValueError):
            plan.call("scene_spawn",CUBE)
        self.assertEqual(len(plan.call("scene_list",{})["entities"]),16)
        with self.assertRaises(ValueError):
            snapshot({"version":True,"entities":[]})

    def test_native_generated_bindings_and_serialization(self):
        with tempfile.TemporaryDirectory() as temp:
            scenes=[]
            for engine in ("unity","unreal"):
                name=engine+"-scene"; output=Path(temp)/engine
                conf=bindings(MANIFEST,{name},engine_options={engine:{"scene_output":output}})[name]
                values=execute(conf,OPS+[("scene_materialize",{}),("scene_materialize",{}),("scene_delete",{"id":"box"})])
                self.assertEqual([i for i,(err,_) in enumerate(values) if err],[4,5,10,11])
                self.assertEqual(values[9][1]["editor_execution"],"pending")
                plan=json.loads((output/"gbd-scene.json").read_text())
                self.assertEqual(plan,values[8][1])
                self.assertEqual(plan["entities"],[{**CUBE,**TRANSFORM}])
                scenes.append(plan)
                if engine=="unity":
                    self.assertTrue((output/"Assets/GBD/Editor/GBDSceneImport.cs").is_file())
                else:
                    self.assertTrue((output/"Scripts/import_portable_scene.py").is_file())
                    self.assertTrue(json.loads((output/"GBDStarter.uproject").read_text())["Plugins"][0]["Enabled"])
            self.assertEqual(scenes[0],scenes[1])

    @unittest.skipUnless(os.getenv("GBD_TEST_BEVY_WORKER"),"Real worker not supplied")
    def test_actual_bevy_scene_parity(self):
        conf=bindings(MANIFEST,{"bevy-control"},engine_options={"bevy":{"tool":Path(os.environ["GBD_TEST_BEVY_WORKER"])}})["bevy-control"]
        rows=execute(conf,OPS)
        plan=Plan()
        for (name,args),(err,value) in zip(OPS,rows):
            try:
                expected=plan.call(name,args)
            except ValueError:
                self.assertTrue(err)
            else:
                self.assertFalse(err)
                self.assertEqual(value,expected)
        self.assertEqual(rows[-1][1]["entities"],[{**CUBE,**TRANSFORM}])

    def test_unreal_importer_fixture_axes_and_save(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/"gbd-scene.json").write_text(json.dumps({"version":1,"entities":[CUBE]}))
            actor=MagicMock();actor.static_mesh_component.set_static_mesh.return_value=True
            actors=MagicMock();actors.spawn_actor_from_class.return_value=actor
            levels=MagicMock();levels.new_level.return_value=True;levels.save_current_level.return_value=True
            api=MagicMock()
            api.Paths.project_dir.return_value=str(root)
            api.EditorAssetLibrary.does_asset_exist.side_effect=[False,True]
            api.load_asset.side_effect=["cube-mesh","sphere-mesh"]
            api.get_editor_subsystem.side_effect=[levels,actors]
            api.Vector.side_effect=lambda *args:args
            path=ROOT/"templates/unreal-3d/Scripts/import_portable_scene.py"
            spec=importlib.util.spec_from_file_location("gbd_import_fixture",path)
            mod=importlib.util.module_from_spec(spec)
            with patch.dict(sys.modules,{"unreal":api}):
                spec.loader.exec_module(mod)
                mod.main()
            actors.spawn_actor_from_class.assert_called_once_with(api.StaticMeshActor,(300,100,-200))
            actor.set_actor_scale3d.assert_called_once_with((3,1,2))
            actor.set_actor_label.assert_called_once_with("box")
            levels.save_current_level.assert_called_once()
            api.log.assert_called_once_with("GBD_PORTABLE_SCENE_PASS")
