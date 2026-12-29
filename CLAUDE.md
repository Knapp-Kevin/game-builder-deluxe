# Unified agent routing and pipeline contract

Use the pinned manifest as the authority. Fail closed on unknown licenses or absent runtime tools. No agent may silently install packages, spend API credits, execute untrusted code, or claim a playtest passed without logs.

1. **Concept and layout:** Plan engine, genre, controls, world scale, content provenance, acceptance criteria and budgets in a project plan before art generation. Optional Apache-2.0 gamedev router is a separate install, not bundled.
2. **2D art and cleanup:** Consult `external/agent-sprite-forge` for sprite/maps workflow; when available, use `external/aseprite-mcp` to perform pixel-level editing. Keep prompts, input ownership, transparency, dimensions and animation metadata. Run `python pipelines/validate_assets.py <asset-folder> --require-alpha`.
3. **3D creation and cleanup:** Optional BYOK asset generator with user-supplied keys, then independent Blender binary plus `external/blender-skills` / `external/blender-open-mcp`. Review topology, LOD, UV, rig, textures, GLB export and triangle budget. Never copy GPL Blender or `ahujasid/mcp-for-blender` source into this repo.
4. **Engine wiring:** Select exactly one target. Godot: `external/godot-mcp`. Unity: separately installed external-only controller; do not bundle the Unity MCP source. Three.js: `external/threejs-devtools-mcp`. Bevy buddy offers examples/source inspection, **not** scene controls. Unreal audio bridge is external-only (vendored GPL ReSID) and not a full engine controller.
5. **Playtest:** Run a supported engine's build/headless or interactive smoke tests; capture version, commands, exit status, logs, screenshots and gameplay assertions. Headless rendering and captured images are not automatically proof of playability. Human review is required where automation lacks evidence.
6. **Handoff:** Produce an asset manifest with attribution, source rights, engine project path, reproducer, validation results, unresolved defects and optional manual tests. No success claim without evidence.

Secrets must remain in a local credential store/environment, never templates or committed MCP configs. User must opt into BYOK network/API charges. Third-party engine and renderer licenses remain separate. Upgrade each pinned Gitlink only after re-reading its exact LICENSE and checking its new dependency/vendor tree.

## Additional method routing

Consult [the qualification queue](docs/ADDITIONAL_RESEARCH.md) for source-reviewed Skillz methods and proposed alternatives. Use narrative/worldbuilding and game-design methods during planning; sprite alignment and engine architecture methods during implementation; sound-design and interactive-fiction review methods during playtest. Historical reference-only/rejected statuses must be respected. Sculta is an external candidate, not an enabled MCP server. No automatic downloads or promotion based on stars.
