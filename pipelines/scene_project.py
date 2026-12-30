#!/usr/bin/env python3
"""Materialize a validated portable scene plan in a new Unity or Unreal project."""
import argparse
import json
from pathlib import Path

if __package__:
    from .create_project import create, ROOT
    from .scene_contract import encode
else:
    from create_project import create, ROOT
    from scene_contract import encode


def materialize(engine, output, scene):
    if engine not in ("unity", "unreal"):
        raise ValueError("Native scene project requires Unity or Unreal")
    data = encode(scene)
    output = Path(output).absolute()
    create(engine, output)
    if engine == "unreal":
        up = output / "GBDStarter.uproject"
        project = json.loads(up.read_text(encoding="utf-8"))
        project["Plugins"] = [{"Name":"PythonScriptPlugin","Enabled":True},{"Name":"EditorScriptingUtilities","Enabled":True}]
        up.write_text(json.dumps(project,indent=2)+"\n",encoding="utf-8")
    with (output / "gbd-scene.json").open("x",encoding="utf-8") as stream:
        stream.write(data)
    return {"engine":engine,"status":"staged","project":str(output),"editor_execution":"pending"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--engine", choices=["unity","unreal"], required=True)
    p.add_argument("--scene", type=Path, required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    try:
        with a.scene.open("rb") as stream:
            raw=stream.read(16385)
        if len(raw)>16384:
            raise ValueError("Scene plan too large")
        print(json.dumps(materialize(a.engine,a.output,json.loads(raw)),indent=2))
    except (ValueError,OSError) as exc:
        p.error(str(exc))


if __name__=="__main__":
    main()
