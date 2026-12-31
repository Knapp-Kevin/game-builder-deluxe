# Multi-engine coverage and acceptance

The orchestrator supports six distinct engine/runtime targets with eight original starter directories. A common small movement-and-goal exercise makes engine behavior comparable without any third-party game artwork. Each uses locally installed, independently licensed runtime software.

## Verified status

| Engine / source | Admission | Evidence | Remaining |
|---|---|---|---|
| Godot 4 | Three original templates | 3/3 headless playtests; original 2D Godot 4.8 PCK byte reproducibility, engine-injected keyboard/controller and fresh restart ([evidence](GODOT_CLOSURE_QUALIFICATION.md)); [official Godot 4.8 Linux x86-64 2D release packaging and integrated CPU performance](GODOT_RELEASE_PERFORMANCE.md) | Visual/human/physical-device review, production persistence, clean-machine and other platforms |
| Unity 6 | Original C# project and editor scene creation command | Original batch build and standalone smoke harness; runner unit tests | Installed-editor execution and visual Play Mode |
| Unreal Engine 5.6 | Original C++ module, game/editor targets and default GameMode | Original UBT, map and standalone game harness; runner unit tests | Installed-editor execution, visual PIE and packaging |
| Bevy 0.18.1 | Original Rust source | `rustc --edition 2024 --test src/lib.rs`: 2/2 rule tests; real headless ECS smoke and graphical cargo check | Visual rendering and physical input |
| Phaser 3.90.0 | Original web project with local npm dependency lock | 2/2 Node tests; headless Chromium 131 actual keyboard goal and reset | Mobile and human acceptance |
| Three.js 0.180.0 | Original web project with local npm dependency lock | 2/2 Node tests; headless Chromium 131 actual WebGL scene, keyboard goal and reset | Broader graphics/browser acceptance, raw MCP remediation |

The browser qualification installed dependencies in disposable sibling copies using the exact lockfiles and disabled install scripts. Both games rendered primitive art, responded to physical keyboard events through browser automation, reached the goal, reset and reported no JavaScript page error. Screenshots of initial/goal states were captured for review. The stock system Chromium executable was missing, so a separately unpacked test-only Chromium runtime (from @sparticuz/chromium@131.0.1) was used with software WebGL in a disposable local environment. Neither the browser nor its binary/license dependency tree is bundled. This is a bounded smoke, not a production visual signoff.

## License gate and upstream routes

- Epic official [Unreal engine skills](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin/tree/0e27bde2b55c5d3f6948532f4296aaa3654d8f4b) (commit 2026-10-23): verified exact MIT LICENSE, SHA-256 `5b337be051359edcdec510103aee15f5f870efb38b6d42eecd685dc3582314a6`. Twelve tracked text files; inspected hook detects project metadata locally, no auto-install or activation. Admitted as pinned reference Gitlink. It requires a separately installed supported engine with official MCP. Epic's [documentation](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor) labels the editor MCP experimental. Do not redistribute Epic engine code or assets.
- [DCC Buddy Unreal](https://github.com/dcc-mcp/dcc-mcp-unreal/tree/313058415cd82a65e6dc459b306e7efcf1fe99ae) (2026-12-28): exact MIT root (SHA-256 `996ccdd37e61acff5617165b3b209bf9f6b5ff8736c9af6b9fe5d13ef4eb215e`) and packaging MIT license inspected, NOTICE reserves independently licensed content. External-only candidate; native adapter, media, transitive dependencies and endpoint authority not cleared.
- [DCC Buddy Unity](https://github.com/dcc-mcp/dcc-mcp-unity/tree/e089a6b1b6ba264554625bfbad1add78c845e5e8) (2026-12-26): exact MIT root and nested Unity UPM LICENSE.md, both SHA-256 `93ba6635fa61cab17d5bfe130f02f74d30ae283011773ac21e68594f8c953228`. External-only candidate; loopback WebSocket bridge, media and dependencies need security/license qualification. CoplayDev and Unity Agent Client remain external-only per [previous audit](ENGINE_QUALIFICATION.md).
- [NightVibes33/UnrealMCP](https://github.com/NightVibes33/UnrealMCP/tree/d6380f66740a6e7b9b1e10c1e50bfedb5c5f80e2) (2026-12-28): no controlling LICENSE located at pin, excluded.
- Phaser, Three.js, and eventemitter3 package archives: exact MIT license texts verified, package SHA-512 integrity matched registry and locks; see [manifest](../manifest.json) and [notices](../THIRD_PARTY_NOTICES.md). Runtime-only local installs, no package code or assets redistributed. Bevy engine remains external with a pinned Cargo dependency graph; no full Cargo transitive or asset audit is claimed. See [native qualification](NATIVE_ENGINE_QUALIFICATION.md).

Unity and Unreal engines are proprietary external runtimes regardless of this repository's MIT license. Generated project sources are original MIT, and user-installed engines/plugins, runtime dependencies and user-supplied assets retain their own terms. No independent editor MCP endpoint is automatically activated by the project factory. Do not use an upstream server on a live project until authentication, authority and rollback are proven.

## Factory

```sh
python pipelines/create_project.py --list
python pipelines/create_project.py --engine threejs --output ../my-three-game
```

Select an ID and a nonexistent directory outside the orchestrator, then follow the local README. The factory copies Git-tracked template source only, not untracked engine cache or dependency directories. It does not download, launch or install software. If copy fails, it leaves the incomplete directory visible rather than deleting user data. Each starter is a distinct target, not a conversion of an existing copyrighted game or a guarantee of automatic cross-engine porting.
