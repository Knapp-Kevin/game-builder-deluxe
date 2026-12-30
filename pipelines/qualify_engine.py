#!/usr/bin/env python3
"""Run bounded native starter qualification in a fresh external project.

No engine installation, MCP activation, arbitrary command arguments or existing-project
changes. Executables must be explicitly supplied and trusted by the operator.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

if __package__:
    from .create_project import ROOT, create
else:
    from create_project import ROOT, create


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as data:
        for block in iter(lambda: data.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def explicit_tool(path):
    path = Path(path).absolute()
    path.resolve(strict=True)  # Validate target but preserve executable basename (e.g. rustup Cargo shim).
    if not path.is_file() or not os.access(path, os.X_OK):
        raise ValueError(f"Expected an executable: {path}")
    # Windows batch files invoke a shell even with shell=False. Use the native UBT exe.
    if os.name == "nt" and path.suffix.lower() != ".exe":
        raise ValueError("On Windows use the native .exe, not a batch file")
    return str(path)


def plan(engine, tool, project, logs, build_tool=None, windows=None):
    if windows is None:
        windows = os.name == "nt"
    if engine == "bevy":
        return [{"name": "ecs", "argv": [tool,"run","--offline","--locked","--no-default-features",
                                         "--features","headless","--bin","gbd-bevy-smoke"],
                 "marker": "PLAYTEST PASS: BEVY ECS"}]
    if engine == "unity":
        player = project / "Build" / ("GBDQualification.exe" if windows else "GBDQualification")
        buildlog = logs / "unity-build.native.log"
        playlog = logs / "unity-runtime.native.log"
        return [
            {"name":"build", "argv":[tool,"-batchmode","-nographics","-quit","-projectPath",str(project),
                                     "-buildTarget","Win64" if windows else "Linux64",
                                     "-executeMethod","GBD.GBDQualification.Build","-logFile",str(buildlog)],
             "marker":"GBD_UNITY_BUILD_PASS", "native_log":str(buildlog), "artifact":str(player)},
            {"name":"runtime", "argv":[str(player),"-batchmode","-nographics","-gbdSmoke","-logFile",str(playlog)],
             "marker":"GBD_UNITY_RUNTIME_PASS","native_log":str(playlog)}
        ]
    if engine == "unreal" and build_tool:
        up = project / "GBDStarter.uproject"
        maplog = logs / "unreal-map.native.log"
        playlog = logs / "unreal-runtime.native.log"
        return [
            {"name":"build", "argv":[build_tool,"GBDStarterEditor","Win64" if windows else "Linux",
                                     "Development",f"-Project={up}","-WaitMutex"], "marker":None},
            {"name":"map", "argv":[tool,str(up),"-run=pythonscript",
                                   f"-script={project / 'Scripts/create_qualification_level.py'}",
                                   "-unattended","-nullrhi","-nosound","-stdout","-FullStdOutLogOutput",f"-abslog={maplog}"],
             "marker":"GBD_UNREAL_MAP_PASS","native_log":str(maplog),
             "artifact":str(project/"Content/Maps/GBDQualification.umap")},
            {"name":"runtime","argv":[tool,str(up),"/Game/Maps/GBDQualification","-game","-GBDSmoke",
                                      "-unattended","-nullrhi","-nosound","-stdout","-FullStdOutLogOutput",f"-abslog={playlog}"],
             "marker":"GBD_UNREAL_RUNTIME_PASS","native_log":str(playlog)}
        ]
    raise ValueError("Unreal requires the installed UnrealBuildTool executable")


def kill_process(proc):
    if os.name == "nt":
        taskkill = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32/taskkill.exe"
        try:
            subprocess.run([str(taskkill),"/PID",str(proc.pid),"/T","/F"],
                           capture_output=True, timeout=15, check=False)
        except (OSError, subprocess.SubprocessError):
            pass
        if proc.poll() is None:
            proc.kill()
    else:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    proc.wait()


def has_marker(paths, marker):
    if not marker:
        return True
    for path in paths:
        if path.is_file():
            with path.open(encoding="utf-8", errors="replace") as stream:
                # Native engines prefix log lines; require a complete final token.
                for line in stream:
                    if line.strip() == marker or line.rstrip().endswith(": " + marker):
                        return True
    return False


def run_stage(stage, project, logs, timeout):
    log = logs / (stage["name"] + ".stdout.log")
    start = time.monotonic()
    record = {"name":stage["name"],"argv":stage["argv"],"status":"fail","returncode":None}
    proc = None
    with log.open("xb") as out:
        try:
            kwargs = {"creationflags":subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session":True}
            proc = subprocess.Popen(stage["argv"],cwd=project,stdout=out,stderr=subprocess.STDOUT,**kwargs)
            record["returncode"] = proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            record["error"] = "stage timeout; process tree termination requested"
            kill_process(proc)
            record["returncode"] = proc.returncode
        except (OSError, ValueError) as exc:
            record["error"] = str(exc)
        except KeyboardInterrupt:
            if proc is not None and proc.poll() is None:
                kill_process(proc)
            record["error"] = "interrupted"
    paths = [log]
    if stage.get("native_log"):
        paths.append(Path(stage["native_log"]))
    record["elapsed_seconds"] = round(time.monotonic()-start,3)
    record["logs"] = [{"path":str(p),"sha256":digest(p),"bytes":p.stat().st_size} for p in paths if p.is_file()]
    record["marker_found"] = has_marker(paths,stage.get("marker"))
    record["artifact_found"] = not stage.get("artifact") or Path(stage["artifact"]).is_file()
    if record["returncode"] == 0 and record["marker_found"] and record["artifact_found"] and "error" not in record:
        record["status"]="pass"
    return record


def qualify(engine, output, tool, build_tool=None, timeout=900):
    if sys.platform not in ("win32","linux"):
        raise ValueError("Qualification runner targets Windows and Linux")
    if not 1 <= timeout <= 3600:
        raise ValueError("Timeout must be 1..3600 seconds per stage")
    tool = explicit_tool(tool)
    build_tool = explicit_tool(build_tool) if build_tool else None
    if engine == "unreal" and not build_tool:
        raise ValueError("Provide --build-tool pointing to UnrealBuildTool")
    output = Path(output).absolute()
    if output.exists() or output.is_symlink() or output.resolve().is_relative_to(ROOT):
        raise ValueError("Choose a new output directory outside the orchestrator")
    output.mkdir()
    project, logs = output/"project", output/"logs"
    logs.mkdir()
    report = {"schema":1,"engine":engine,"status":"fail","stages":[]}
    try:
        create(engine,project)
        report["source_commit"] = subprocess.check_output(["git","-C",str(ROOT),"rev-parse","HEAD"],text=True).strip()
        report["source_files"] = {p.relative_to(project).as_posix():digest(p) for p in sorted(project.rglob("*")) if p.is_file()}
        if engine == "unreal":
            # Only the fresh copy is modified. Built-in editor plugins are external.
            up = project/"GBDStarter.uproject"
            data=json.loads(up.read_text(encoding="utf-8"))
            data["Plugins"]=[{"Name":"PythonScriptPlugin","Enabled":True},{"Name":"EditorScriptingUtilities","Enabled":True}]
            up.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
            report["qualification_project_sha256"]=digest(up)
        for stage in plan(engine,tool,project,logs,build_tool):
            result=run_stage(stage,project,logs,timeout)
            report["stages"].append(result)
            if result["status"] != "pass":
                break
        else:
            report["status"]="pass"
    except (OSError,ValueError,subprocess.SubprocessError) as exc:
        report["error"]=str(exc)
    with (output/"qualification.json").open("x",encoding="utf-8") as f:
        json.dump(report,f,indent=2); f.write("\n")
    return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--engine",choices=["bevy","unity","unreal"],required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--tool",type=Path,required=True,help="Explicit path to Cargo or trusted editor executable")
    p.add_argument("--build-tool",type=Path,help="Explicit path to UnrealBuildTool")
    p.add_argument("--timeout",type=int,default=900)
    a=p.parse_args()
    try:
        result=qualify(a.engine,a.output,a.tool,a.build_tool,a.timeout)
    except (ValueError,OSError) as exc:
        p.error(str(exc))
    print(json.dumps({"engine":a.engine,"status":result["status"],"report":str(a.output/"qualification.json")},indent=2))
    return int(result["status"]!="pass")


if __name__=="__main__":
    raise SystemExit(main())
