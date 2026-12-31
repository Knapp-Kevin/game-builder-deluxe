"""Opt-in Linux 2D release export with verified official Godot 4.8 archive.

No acquisition, installation to the host's user directory, or distribution.
The operator must separately obtain the exact official archive lawfully.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile

from reproduce_godot_closure import ROOT, PRESET, env_for, host, run, sha

ASSET_URL = "https://github.com/godotengine/godot-builds/releases/download/4.8-stable/Godot_v4.8-stable_export_templates.tpz"
ARCHIVE_SIZE = 1351038273
ARCHIVE_SHA256 = "b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78"
ARCHIVE_SHA512 = "1a9f118018565249d83751c9278940b08c1c00bf5c02951a55741a122cefed497fe7178832ec3818b3887f7adab03b0e4f07b0526080325292d2a08679f7e307"
MEMBER = "templates/linux_release.x86_64"
VERSION_MEMBER = "templates/version.txt"


def file_digests(path):
    h256, h512 = hashlib.sha256(), hashlib.sha512()
    with path.open("rb") as fd:
        while data := fd.read(1024*1024):
            h256.update(data)
            h512.update(data)
    return h256.hexdigest(), h512.hexdigest()


def extract_verified(archive, target):
    # Hash must match both independently published release metadata/digest file.
    assert archive.is_file() and archive.stat().st_size == ARCHIVE_SIZE
    assert file_digests(archive) == (ARCHIVE_SHA256,ARCHIVE_SHA512), "Archive digest mismatch"
    with zipfile.ZipFile(archive) as z:
        assert z.namelist().count(VERSION_MEMBER) == z.namelist().count(MEMBER) == 1
        assert z.getinfo(VERSION_MEMBER).file_size < 128
        version = z.read(VERSION_MEMBER).decode("ascii").strip()
        assert version == "4.8.stable", version
        info = z.getinfo(MEMBER)
        mode = info.external_attr >> 16
        assert not info.is_dir() and not stat.S_ISLNK(mode) and 0 < info.file_size < 512*1024*1024
        # Extract only the expected regular ELF member to an explicit local path.
        with z.open(info) as src, target.open("xb") as dst:
            shutil.copyfileobj(src,dst,1024*1024)
        assert target.stat().st_size == info.file_size
    target.chmod(0o755)
    assert target.open("rb").read(4) == b"\x7fELF"
    return version


def package(godot, work, template, version):
    work.mkdir()
    env = env_for(work)
    project = work/"project"
    run([sys.executable,ROOT/"pipelines/create_project.py","--engine","godot-2d","--output",project],work,env)
    sources = {p.relative_to(project).as_posix():sha(p.read_bytes())
               for p in sorted(project.rglob("*")) if p.is_file()}
    # Use the editor's ordinary release-template lookup, with disposable XDG root.
    # No custom template/pck section fix or host install.
    template_dir = Path(env["XDG_DATA_HOME"])/"godot"/"export_templates"/version
    template_dir.mkdir(parents=True)
    shutil.copy2(template,template_dir/"linux_release.x86_64")
    preset = PRESET.replace("binary_format/embed_pck=false",
                            'binary_format/embed_pck=true\nbinary_format/architecture="x86_64"')
    (project/"export_presets.cfg").write_text(preset)
    output = work/"output"
    output.mkdir()
    exe = output/"game.x86_64"
    run([godot,"--headless","--path",project,"--export-release","Linux",exe],work,env)
    assert list(output.iterdir()) == [exe] and os.access(exe,os.X_OK)
    sections = run(["readelf","-SW",exe],work,env)
    match = re.search(r"\bpck\s+PROGBITS\s+[0-9a-f]+\s+([0-9a-f]+)\s+([0-9a-f]+)",sections)
    assert match, "Expected embedded PCK section in official exported Linux ELF"
    offset,length = (int(x,16) for x in match.groups())
    data = exe.read_bytes()
    assert 0 < offset < offset+length <= len(data) and data[offset:offset+4] == b"GDPC"
    isolated = work/"isolated"
    isolated.mkdir()
    shutil.move(exe,isolated/exe.name)
    launch_env = dict(env,PATH="/usr/bin:/bin")
    # Deliberately require positive smoke marker, not merely a zero process exit.
    output = run([isolated/exe.name,"--headless","--","--smoke"],isolated,launch_env,"PLAYTEST PASS")
    assert "ERROR:" not in output and list(isolated.iterdir()) == [isolated/exe.name]
    return {"source":sources,"export_exit":0,"executable_bytes":len(data),
            "executable_sha256":sha(data),"embedded_pck_offset":offset,
            "embedded_pck_bytes":length,"embedded_pck_sha256":sha(data[offset:offset+length]),
            "launch":"PLAYTEST PASS","sidecar_count":0}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive",type=Path,required=True)
    args=parser.parse_args()
    godot = shutil.which("godot")
    if not godot or not shutil.which("readelf"):
        raise SystemExit("Existing trusted matching Godot editor and readelf required")
    editor_version=subprocess.check_output([godot,"--version"],text=True).strip()
    assert editor_version == "4.8.stable.official.6b1d9928d", editor_version
    assert host()["system"] == "Linux" and host()["machine"] == "x86_64"
    evidence = {"baseline_commit":subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
                "godot":editor_version,"editor_sha256":sha(Path(godot).resolve().read_bytes()),
                "reproducer_sha256":sha(Path(__file__).read_bytes()),
                "helper_sha256":sha((ROOT/"tests/reproduce_godot_closure.py").read_bytes()),
                "host":host(),"archive_url":ASSET_URL,"archive_size":ARCHIVE_SIZE,
                "archive_sha256":ARCHIVE_SHA256,"archive_sha512":ARCHIVE_SHA512,
                "member":MEMBER,"target":"linux-x86_64","physical_playtest":"NOT_RUN",
                "clean_machine":"NOT_RUN","distribution":"NOT_RUN"}
    with tempfile.TemporaryDirectory(prefix="gbd-official-release-") as temp:
        work=Path(temp)
        template=work/"linux_release.x86_64"
        version=extract_verified(args.archive,template)
        template_version=subprocess.check_output([template,"--version"],cwd=work,text=True,timeout=30).strip()
        assert template_version == editor_version, (template_version,editor_version)
        evidence.update({"template_version":template_version,"archive_version":version,
                         "template_bytes":template.stat().st_size,
                         "template_sha256":sha(template.read_bytes())})
        evidence["runs"]=[package(godot,work/f"export{i}",template,version) for i in range(2)]
        assert evidence["runs"][0] == evidence["runs"][1], evidence["runs"]
        evidence["raw_executable_identical"]=True
    print(json.dumps(evidence,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
