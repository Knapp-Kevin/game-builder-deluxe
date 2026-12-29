# Game Builder Deluxe

MIT-licensed orchestrator scaffold with pinned MIT Git submodules, optional out-of-tree runtimes, BYOK configuration templates and deterministic asset metadata validators. **Not yet an end-to-end proven game generator.**

## Bootstrap

```sh
git clone --recurse-submodules https://github.com/Knapp-Kevin/game-builder-deluxe.git
cd game-builder-deluxe
python pipelines/bootstrap.py --strict
python -m unittest discover -s tests -v
```

If cloned without `--recurse-submodules`, run `git submodule update --init --recursive` first. Python 3.10+ and git are required. Node, uv, FFmpeg, Aseprite, Blender, Godot, Unity, Unreal, Rust and runtime packages are optional based on chosen pipeline. Review their independent licenses.

## MCP examples

```sh
python pipelines/configure_mcp.py --client claude --output .local/claude.mcp.json --enable godot
python pipelines/configure_mcp.py --client cursor --output .local/cursor.mcp.json --enable threejs
python pipelines/configure_mcp.py --client codex --output .local/codex-mcp.toml --enable bevy
```

These are reviewable client configuration **snippets**, not automatic integration into installed apps. `npx` executions may resolve packages from npm; pin versions separately for runtime reproducibility. Other MCP servers require their upstream setup. BYOK connector files do not claim an official provider MCP endpoint exists.

Validate local files: `python pipelines/validate_assets.py assets/2d --require-alpha` or `python pipelines/validate_assets.py assets/3d --max-triangles 100000`. These validate PNG headers and GLB triangle counts, not image legality, rendering correctness, rigging or gameplay.

## Licensing and boundaries

The root MIT license covers only authored orchestrator source. `THIRD_PARTY_NOTICES.md` contains the verbatim upstream MIT licenses for pinned Gitlinks. `RESEARCH_MATRIX.md` explains excluded GPL/AGPL/CC0 components and the external Apache-2.0 skill router. Engines, SaaS terms and generated assets are independently governed. `AGENTS.md` defines stage gates and evidence.

## Reproducibility

Gitlink commits are pinned in both `.gitmodules` and `manifest.json`. The connector created Gitlinks directly, so a real clone must still verify `git submodule status` and executable MCP startup. Runtime npm packages in generated snippets are **not yet version-pinned** and must not be represented as reproducible locked installs. No rendered game or actual engine playtest is included.
