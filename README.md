# Game Builder Deluxe

![Game Builder Deluxe: a tile grid, a 3D cube and connected pipeline nodes](docs/assets/banner.svg)

[![License: MIT](https://img.shields.io/badge/license-MIT-2d947f)](LICENSE)
[![Engine starters: 8](https://img.shields.io/badge/engine%20starters-8-478cbf)](#choose-an-engine)
[![Engine targets: 6](https://img.shields.io/badge/engine%20targets-6-2d947f)](#choose-an-engine)

Building a game with AI often means juggling disconnected art tools, 3D editors, game engines and agent instructions. Each handoff creates another opportunity for incompatible assets, broken builds or unclear licensing.

Game Builder Deluxe brings those steps into a single open-source workflow. It connects independently pinned creative tools, provides agent routing rules, validates local assets, generates Model Context Protocol (MCP) client configurations and ships runnable 2D, HD-2D and 3D starter projects. Start with the engine that fits your game: Godot, Unity, Unreal Engine, Bevy, Phaser or Three.js. Each route has its own starter source, setup instructions, and explicit qualification status.

**Status:** early development. Godot (three starters), Phaser and Three.js have passed bounded runtime playtests. Bevy has passed real headless ECS gameplay and graphical starter compile checks; Unity and Unreal have native qualification harnesses awaiting installed-editor acceptance. This is not yet an autonomous, end-to-end game generator.

## Contents

- [Choose an engine](#choose-an-engine)
- [Native engine qualification](#native-engine-qualification)
- [Portable scene control](#portable-scene-control)
- [Quick start](#quick-start)
- [Component inventory](#component-inventory)
- [Choose a workflow](#choose-a-workflow)
- [Connect your agent](#connect-your-agent)
- [Validate assets](#validate-assets)
- [Architecture and verification](#architecture-and-verification)
- [Licensing and contribution](#licensing-and-contribution)

## Choose an engine

| Engine | Starter projects | Verification | Agent control |
|---|---|---|---|
| **Godot 4** | [2D](templates/2d-top-down), [HD-2D](templates/hd-2d), [3D](templates/3d-prototype) | 3/3 headless playtests | Pinned Godot MCP qualified |
| **Unity 6** | [3D C# project](templates/unity-3d) | Batch build/player harness; editor acceptance pending | Original scene planner + qualification MCP; live editor held |
| **Unreal Engine 5** | [3D C++ project](templates/unreal-3d) | UBT/map/game harness; native execution pending | Original scene planner + qualification MCP; [Epic MIT skills](external/unreal-engine-skills); live editor MCP held |
| **Bevy 0.18.1** | [2D Rust project](templates/bevy-2d) | ECS gameplay and graphical compile passed; visual run pending | Reference, gameplay and ECS scene control MCPs qualified |
| **Phaser 3** | [2D browser project](templates/phaser-2d) | Headless browser playtest passed | Source-first agent workflow |
| **Three.js** | [3D browser project](templates/threejs-3d) | Headless browser playtest passed | Source-first workflow; raw DevTools MCP held |

Create a standalone project without copying the orchestrator or its dependencies:

```sh
python pipelines/create_project.py --list
python pipelines/create_project.py --engine unity --output ../my-unity-game
python pipelines/create_project.py --engine unreal --output ../my-unreal-game
```

Use the generated project's README for setup. The factory copies only tracked starter source into a new directory, never installs engines or overwrites a project. See [engine coverage](docs/ENGINE_STARTERS.md) for evidence, optional upstream routes, license boundaries and remaining acceptance gates.

## Native engine qualification

Run the [native qualification harness](docs/NATIVE_ENGINE_QUALIFICATION.md) in a fresh external project with explicitly supplied engine tools. It records commands, source hashes, exit codes, markers and log hashes. Bevy is verified headlessly; Unity and Unreal remain pending native execution.

## Portable scene control

The [common scene contract](docs/SCENE_CONTROL.md) supports primitive spawning, transform, deletion and serialization in a real headless Bevy ECS session and identical staged Unity/Unreal scene plans. Native editor imports are implemented but still awaiting execution.

## Quick start

Install Git and Python 3.10 or newer. Engines and tools are selected per project: Godot for Godot starters; Node/npm and a browser for Phaser/Three.js; Rust/Cargo for Bevy; separately licensed Unity or Unreal editors for native projects. Optional asset tools include FFmpeg, Blender, Aseprite and uv.

Clone the current development baseline from main:

```sh
git clone --recurse-submodules https://github.com/Knapp-Kevin/game-builder-deluxe.git
cd game-builder-deluxe
python pipelines/bootstrap.py --strict
python pipelines/audit_licenses.py
python pipelines/create_project.py --list
# Example: Godot 2D (requires Godot on PATH)
godot --path templates/2d-top-down
```

A successful first launch opens a small playable prototype. Use the arrow keys to move the green player to the gold goal. No API key or generated art is required.

For a deterministic local smoke check:

```sh
godot --headless --path templates/2d-top-down -- --smoke
```

Expected output contains `PLAYTEST PASS` and the process exits zero. This checks movement and goal detection without claiming visual or human playability validation. If Git submodules were omitted, initialize them with `git submodule update --init --recursive` before bootstrapping.

## Component inventory

The [component admission register](docs/COMPONENT_ADMISSION.md) distinguishes pinned MIT source references, separately isolated Apache-2.0 source references, and external-only, held or rejected candidates. The inventory includes historical MIT [DCC Buddy Blender](external/dcc-mcp-blender) and [DCC Buddy Core](external/dcc-mcp-core) source references; neither is enabled, and they are not compatible runtime partners. The [gamedev router v1.0.0](isolated/awesome-gamedev-agent-skills) is also pinned as an isolated Apache-2.0 source reference only. The [scoped package lock](source-packages.lock.json) also pins twenty-five verified MIT source boundaries across existing candidates, including DCC Buddy Core Python source, Unity and Blender wheels, Unreal native and selected domain skill source, Coplay Unity server wheel, Sculta Python and Rust source, Pixelorama GIF exporter, Unity Agent Client, GodSVG, Vecto3d, O-Voxel, Chatterbox and TRELLIS.2 without bundling whole repositories or enabling dependencies. The separate [isolated source lock](isolated-source-packages.lock.json) records 57 isolated Apache-2.0 source boundaries: two Kokoro scopes and 55 GameFactory-3A scopes (868 files covering agent skills, task pipelines, five engine adapter families, model wrappers, asset operators and selected tests). Exact upstream MIT notices are preserved for the copied TRELLIS/O-Voxel code. No full GameFactory Gitlink, voices, weights, published wheels, runtime, external assets or nonpermissive vendor code are admitted. Source admission does not enable an upstream runtime. Current scope is incorporating already-discovered components; new scene features and engine controls are paused.

## Choose a workflow

| Goal | Start here | Implementation boundary |
|---|---|---|
| 2D top-down | [2D Godot template](templates/2d-top-down/README.md) | Runnable primitive-art prototype |
| HD-2D | [HD-2D Godot template](templates/hd-2d/README.md) | Billboard character in a 3D scene |
| 3D | [3D Godot template](templates/3d-prototype/README.md) | Runnable primitive geometry prototype |
| Sprite art and maps | [Agent Sprite Forge](external/agent-sprite-forge), [Aseprite MCP](external/aseprite-mcp) | Upstream setup and applicable editor required |
| Model cleanup and export | [Blender Skills](external/blender-skills), [Blender Open MCP](external/blender-open-mcp) | Separate Blender installation |
| Bevy | [Read-only Bevy reference MCP](docs/ENGINE_QUALIFICATION.md#bevy-admitted-read-only-reference-route) | Source lookup; see [headless ECS controls](docs/ENGINE_CONTROL.md) for state, movement and reset |
| Unity / Unreal / web | [Engine starters](docs/ENGINE_STARTERS.md) | Native editor or browser workflow; [native qualification MCPs](docs/ENGINE_CONTROL.md) for Unity/Unreal |
| Creative workflows | [Scenario Skills](external/scenario-skills), [Ludo CLI (external candidate)](https://github.com/Ludo-AI/ludo-cli) | Service features require user-owned credentials |
| Local sprite export, procedural 3D and NPC speech | [External adapters](docs/EXTERNAL_ADAPTERS.md) | Pixelorama, Sculta and Kokoro; bounded Linux/Godot handoff passed, external only |
| Game-engine and story methods | [Godot Skills](external/godot-skills), [Narrative Skills](external/narrative-skills), [game/Web3D references](external/game-web3d-skills) | MIT pinned reference-only; historical method restrictions, no automatic installation |
| Standalone authoring IDE reference | [Agent Game Forge](isolated/agent-game-forge) | Isolated Apache-2.0 source only; not installed or activated |
| Branching narrative | [Narrative fixture](templates/narrative/harbor.json) | Structural validation with `pipelines/validate_narrative.py` |
| Additional candidates | [Research extension](docs/ADDITIONAL_RESEARCH.md) | Further candidates and admission gates |

## Connect your agent

First build the Godot MCP server from its audited Gitlink. The commands below install dependencies in the upstream checkout and build its local server; review the dependency lock before running them.

```sh
cd external/godot-mcp
npm ci --ignore-scripts --no-audit --no-fund
npm run build
cd ../..
python pipelines/configure_mcp.py --client claude --output .local/claude.mcp.json --enable godot
python pipelines/configure_mcp.py --client cursor --output .local/cursor.mcp.json --enable godot
python pipelines/configure_mcp.py --client codex --output .local/codex-mcp.toml --enable godot
python pipelines/smoke_mcp.py .local/claude.mcp.json
```

The smoke check initializes the server over stdio, enumerates tools and invokes the read-only Godot version tool. Review the generated snippets before incorporating them into your client's settings. The generator never installs a package, changes a client configuration or reads credentials. Server executables are resolved from the pinned checkout's local build outputs, not floating npm packages.

The original dependency-free Bevy reference MCP is available with an explicit examples directory. The [engine-control guide](docs/ENGINE_CONTROL.md) adds verified Bevy headless ECS state/movement/reset and one-shot Unity/Unreal qualification MCPs. Raw Bevy Buddy, Three.js DevTools and live Unity/Unreal editor bridges remain held pending security and native acceptance. See [engine qualification](docs/ENGINE_QUALIFICATION.md) for evidence and binding commands. Other tools need upstream-specific setup. [BYOK connector templates](connectors/) are disabled placeholders and do not assert that a provider has an official MCP endpoint.

## Validate assets

```sh
python pipelines/validate_assets.py assets/2d --require-alpha
python pipelines/validate_assets.py assets/3d --max-triangles 100000
```

Use your own asset paths. PNG validation checks chunk integrity, decoded scanline size, dimensions and explicit alpha-channel presence for supported non-interlaced 8-bit images. GLB validation checks its structure, buffer bounds and triangle-list counts. These are bounded structural checks, not complete glTF conformance tests, mesh topology, alpha-content or visual quality analysis.

Generated art and model weights are not automatically MIT-licensed. Preserve provenance, attribution and usage rights for each output.

## Architecture and verification

See the [architecture index](ARCHITECTURE_INDEX.md), [governance](GOVERNANCE.md), [security policy](SECURITY.md), [maintainer roster](MAINTAINERS.md) and [repository preparation actions](docs/repository-preparation.md). Kevin Knapp is the accountable owner, private vulnerability reporting is enabled and only main is supported. Native Qortara checks remain pending.

```mermaid
flowchart LR
    A[Concept and game plan] --> B[Asset generation and cleanup]
    B --> C[Asset validation]
    C --> D[Chosen engine]
    D --> E[Playtest and evidence]
    E -->|Defects| A
```

The diagram describes the intended workflow, not an automatically executing scheduler. An agent coordinates stages using [AGENTS.md](AGENTS.md), mirrored in [CLAUDE.md](CLAUDE.md). The machine-readable [manifest](manifest.json) records pinned upstream sources and available bindings; [bootstrap](pipelines/bootstrap.py) checks sources and tool availability; [license audit](pipelines/audit_licenses.py) checks source pins and notices.

```sh
git submodule status
python pipelines/bootstrap.py --strict
python pipelines/audit_licenses.py
python -m unittest discover -s tests -v
```

See [qualification evidence](docs/QUALIFICATION.md) for observed results, limitations and remaining acceptance gates. Root-source and nested-license screening does not establish complete transitive dependency or asset rights.

## Licensing and contribution

Original orchestration code and starter projects are released under the [MIT License](LICENSE). The pinned upstream sources retain their own terms; see [third-party notices](THIRD_PARTY_NOTICES.md) and the [research matrix](RESEARCH_MATRIX.md).

GPL/AGPL code, incompatible Unity package source, and Ludo CLI’s out-of-allowlist/unclear test assets are excluded from the bundled Gitlinks. External engines, locally installed dependencies, hosted services and generated assets remain independently licensed. Review and opt into any provider costs before use.

To propose a tool, open an [issue](https://github.com/Knapp-Kevin/game-builder-deluxe/issues) with its exact source revision, license evidence, differentiated capability, runtime prerequisites and a reproducible acceptance test. Prefer a small proven integration over a large collection of unqualified repositories.
