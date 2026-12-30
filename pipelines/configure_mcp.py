#!/usr/bin/env python3
"""Generate MCP snippets from built, pinned local sources; never install packages."""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def bindings(manifest, names, root=ROOT, bevy_examples=None, engine_options=None):
    if __package__:
        from .engine_control_mcp import Native, NativeScene, explicit_tool
    else:
        from engine_control_mcp import Native, NativeScene, explicit_tool
    engine_options = engine_options or {}
    entries = {}
    sources = {s["name"]: s for s in manifest["submodules"]}
    for item in manifest["mcp_entries"]:
        if item["name"] not in names:
            continue
        if item.get("status") == "held":
            raise ValueError(f"Engine route held: {item['name']}. See docs/ENGINE_QUALIFICATION.md")
        if item["name"] in ("unity-scene","unreal-scene"):
            engine=item["name"].split("-")[0]
            output=engine_options.get(engine,{}).get("scene_output")
            if not output:
                raise ValueError("Explicit external scene output required")
            native=NativeScene(engine,output)
            entries[item["name"]]={"command":sys.executable,"args":[str(root/"pipelines/engine_control_mcp.py"),"--engine",engine,"--scene-plan","--output",str(native.output)]}
            continue
        if item["name"] in ("bevy-control", "unity-qualification", "unreal-qualification"):
            engine = item["name"].split("-")[0]
            options = engine_options.get(engine, {})
            if not options.get("tool"):
                raise ValueError(f"Explicit trusted executable required for {item['name']}")
            args = [str(root / "pipelines/engine_control_mcp.py"), "--engine", engine,
                    "--tool", explicit_tool(options["tool"])]
            if engine != "bevy":
                if not options.get("output"):
                    raise ValueError(f"Explicit external output required for {item['name']}")
                native = Native(engine, options["tool"], options["output"], options.get("build_tool"))
                args += ["--output", str(native.output)]
                if native.build_tool:
                    args += ["--build-tool", native.build_tool]
            entries[item["name"]] = {"command": sys.executable, "args": args}
            continue
        if item["name"] == "bevy-reference":
            if bevy_examples is None:
                raise ValueError("--bevy-examples is required for the reference route")
            folder = bevy_examples.resolve(strict=True)
            if folder.name != "examples" or not folder.is_dir():
                raise ValueError("Select a specific Bevy examples directory")
            entries[item["name"]] = {"command": sys.executable, "args": [str(root / "pipelines/bevy_reference_mcp.py"), "--examples", str(folder)]}
            continue
        source = sources[item["source"]]
        folder = root / source["path"]
        result = subprocess.run(["git", "-C", str(folder), "rev-parse", "HEAD"],
                                capture_output=True, text=True, check=True)
        if result.stdout.strip() != source["commit"]:
            raise ValueError(f"Incorrect source pin: {folder}")
        if not (folder / ".git").exists():
            raise ValueError(f"Uninitialized submodule: {folder}")
        status = subprocess.run(["git", "-C", str(folder), "status", "--porcelain"],
                                capture_output=True, text=True, check=True)
        if status.stdout.strip():
            raise ValueError(f"Dirty source checkout: {folder}")
        executable = shutil.which(item["command"])
        if not executable:
            raise ValueError(f"Missing command: {item['command']}")
        script = (folder / item["args"][0]).resolve()
        if not script.is_relative_to(folder.resolve()) or not script.is_file():
            raise ValueError(f"Build pinned upstream before enabling: {script}")
        entries[item["name"]] = {"command": executable, "args": [str(script)]}
    return entries


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--client", required=True, choices=["claude", "cursor", "codex"])
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--enable", action="append", choices=[e["name"] for e in manifest["mcp_entries"]], default=[])
    p.add_argument("--bevy-examples", type=Path)
    p.add_argument("--bevy-worker", type=Path)
    p.add_argument("--unity-editor", type=Path)
    p.add_argument("--unity-output", type=Path)
    p.add_argument("--unity-scene-output", type=Path)
    p.add_argument("--unreal-editor", type=Path)
    p.add_argument("--unreal-build-tool", type=Path)
    p.add_argument("--unreal-output", type=Path)
    p.add_argument("--unreal-scene-output", type=Path)
    p.add_argument("--force", action="store_true")
    args = p.parse_args()
    if args.output.exists() and not args.force:
        p.error("Output exists; supply --force to replace")
    try:
        entries = bindings(manifest, set(args.enable), bevy_examples=args.bevy_examples, engine_options={
            "bevy": {"tool": args.bevy_worker},
            "unity": {"tool": args.unity_editor, "output": args.unity_output, "scene_output":args.unity_scene_output},
            "unreal": {"tool": args.unreal_editor, "output": args.unreal_output, "build_tool": args.unreal_build_tool, "scene_output":args.unreal_scene_output},
        })
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        p.error(str(exc))
    if args.client == "codex":
        lines = ["# Review before adding to ~/.codex/config.toml."]
        for key, binding in entries.items():
            lines += ["[mcp_servers." + key + "]", "command = " + json.dumps(binding["command"]), "args = " + json.dumps(binding["args"]), ""]
        content = "\n".join(lines) + "\n"
    else:
        content = json.dumps({"mcpServers": entries}, indent=2) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(content, encoding="utf-8")
    print(f"Wrote {args.output}; enabled {len(entries)} MCP server(s), no credentials.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
