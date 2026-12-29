#!/usr/bin/env python3
"""Write inspectable MCP snippets without reading or persisting credentials."""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BINDINGS = {
    "godot": {"command": "npx", "args": ["--yes", "@coding-solo/godot-mcp"]},
    "threejs": {"command": "npx", "args": ["--yes", "threejs-devtools-mcp"]},
    "bevy": {"command": "npx", "args": ["--yes", "bevy-buddy"]},
}
SOURCES = {"godot": "godot-mcp", "threejs": "threejs-devtools-mcp", "bevy": "bevy-buddy"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--client", required=True, choices=["claude", "cursor", "codex"])
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--enable", action="append", choices=sorted(BINDINGS), default=[])
    p.add_argument("--force", action="store_true", help="Permit replacement of an existing file")
    args = p.parse_args()
    if args.output.exists() and not args.force:
        p.error("Output exists; supply --force to replace")
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    allowed = {x["name"] for x in manifest["submodules"]}
    entries = {}
    for key in sorted(set(args.enable)):
        if SOURCES[key] not in allowed:
            p.error("Upstream not in verified manifest: " + key)
        if not shutil.which("npx"):
            p.error("npx must be installed to enable " + key)
        entries[key] = BINDINGS[key]
    if args.client == "codex":
        lines = ["# Add these sections to ~/.codex/config.toml after review."]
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
