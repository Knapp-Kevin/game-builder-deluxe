# Unreal Engine 3D starter

**Qualification:** original C++ project source; Unreal Build Tool compilation, map generation and PIE acceptance pending. Target Unreal Engine 5.6 (newer compatible versions may require migration). No Unreal Engine source, binary, generated level or proprietary asset is bundled.

1. Run `python pipelines/create_project.py --engine unreal --output ../my-unreal-game` from the orchestrator.
2. With an independently installed Unreal Editor and C++ toolchain (e.g., Windows Visual Studio with Game Development with C++), open `GBDStarter.uproject`. Generate IDE files/build the project if prompted; do not override engine license requirements.
3. Make a new **Empty Level**, save it under `Content/Maps/Prototype.umap`, and place a Player Start at the origin. Check World Settings uses GBDGameMode (project default is set in `Config/DefaultEngine.ini`). Set the new map as Editor Startup Map and Game Default Map if building a player.
4. Play in Editor. The original game mode assembles primitive geometry, light and beacon at runtime; the pawn supplies its fixed camera and keyboard controls. Move using arrows/WASD, reach the beacon and press R to reset. Look for `PLAYTEST PASS` in Output Log. The `-GBDSmoke` command-line flag drives the pawn automatically in a running game; it does not itself launch PIE or exit the engine.

The project references basic shapes provided by the installed engine at runtime; it does not redistribute them. Epic's separate [official Unreal MCP](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor) is an experimental editor feature in supported releases, not included in this source project. The pinned MIT [Epic agent skills](https://github.com/Knapp-Kevin/game-builder-deluxe/tree/main/external/unreal-engine-skills) are available as reference; do not auto-enable hooks, or enable a live editor bridge without a separate local security and write-scope review.
