# Game Builder Deluxe

![Game Builder Deluxe: a tile grid, a 3D cube and connected pipeline nodes](docs/assets/banner.svg)

[![Root license: MIT](https://img.shields.io/badge/root%20license-MIT-2d947f)](LICENSE)
[![Engine targets: 6](https://img.shields.io/badge/engine%20targets-6-478cbf)](#choose-an-engine)
[![Engine starters: 8](https://img.shields.io/badge/engine%20starters-8-478cbf)](#choose-an-engine)
[![Bounded headless smoke-tested targets: 4 of 6](https://img.shields.io/badge/headless%20smoke%20targets-4%20of%206-2d947f)](docs/ENGINE_STARTERS.md)
[![Source references: 351](https://img.shields.io/badge/source%20references-351-478cbf)](#component-inventory)
[![Security reporting: private](https://img.shields.io/badge/security%20reporting-private-478cbf)](SECURITY.md)

Building a game with AI often means juggling disconnected art tools, 3D editors, game engines and agent instructions. Each handoff creates another opportunity for incompatible assets, broken builds or unclear licensing.

Game Builder Deluxe brings those steps into a single open-source workflow. It curates and verifies creative tools, provides agent routing rules, validates local assets, generates Model Context Protocol (MCP) client configurations, and supplies original 2D, HD-2D and 3D starter source. Start with the engine that fits your game: Godot, Unity, Unreal Engine, Bevy, Phaser or Three.js. Each route has its own starter source, setup instructions, and explicit qualification status.

**Status: development baseline on main.** Six engine targets, eight original starters, a curated multi-stage toolkit and verified bounded workflows. Godot, Phaser, Three.js and headless Bevy have passed runtime smoke tests; Unity and Unreal starter source, batch qualification and scene planners are implemented, but installed-editor acceptance remains pending. Source references are not automatically installed or enabled. Game Builder Deluxe is a toolkit for human-directed, AI-assisted game development, with developers choosing the tools, workflows and level of automation.

**Start here:** [create a project](#quick-start), [compare engines](#choose-an-engine), or [discover the toolkit](#component-inventory).

**Active build reference:** [read the readiness assessment and practical vertical-slice handoff checklist](docs/ACTIVE_BUILD_READINESS.md#practical-vertical-slice-handoff-checklist). Use this repository as a pinned technical playbook, source registry and starter foundation for a separate original game project. Godot 2D is the strongest qualified starting route; no autonomous generation or production-wide runtime approval is claimed.

**Character-led projects:** [character production playbook](docs/CHARACTER_PRODUCTION.md) prioritizes legitimate asset discovery and adaptation before generating missing geometry, with budget and rights gates, sequential fit/layer checkpoints, visual acceptance before expensive animation, and portable live qualification before selecting the production renderer. Research gaps are documented separately; no end-to-end character pipeline is claimed.

**Asset-first production:** [zero-cost external asset library qualification](docs/ZERO_COST_ASSET_LIBRARY_QUALIFICATION.md) records sampled prop/lighting, PBR material, HUD icon and environmental audio intake/adaptation evidence, and the [Kenney/Quaternius follow-up](docs/KENNEY_QUATERNIUS_QUALIFICATION.md) records exact atlas parity, 100 interface sound decodes, real source animation playback and nine clips retargeted to an independent diagnostic rig with native Godot playback. These are project-local external referrals, not bundled libraries, new integrations or production engine acceptance.

## Contents

- [North Star](#north-star)
- [Quick start](#quick-start)
- [Choose an engine](#choose-an-engine)
- [Standout upstream projects](#standout-upstream-projects)
- [Component inventory](#component-inventory)
- [Choose a workflow](#choose-a-workflow)
- [Connect your agent](#connect-your-agent)
- [Native engine qualification](#native-engine-qualification)
- [Portable scene control](#portable-scene-control)
- [Validate assets](#validate-assets)
- [Architecture and verification](#architecture-and-verification)
- [Licensing and contribution](#licensing-and-contribution)

## North Star

**Establish the most comprehensive, interoperable, openly accessible collection of skills, tools and workflows for building games through generative AI, spanning the complete game development lifecycle.**

Our mission is to discover, qualify, organize, unify and articulate the best available capabilities, so developers and AI agents can choose the right tools for each stage rather than rebuild existing solutions. Game Builder Deluxe is an orchestrator, not a competing game engine or generative model.

| Strategic pillar | What it means |
|---|---|
| Discovery | Identify complementary capabilities across the existing ecosystem. |
| Qualification | Verify provenance, licensing, compatibility, security and functionality at the appropriate evidence level. |
| Consolidation | Prefer cohesive, differentiated capabilities over duplicated or unqualified repositories. |
| Orchestration | Coordinate tools and agents across concept, art, geometry, audio, engine wiring, playtesting and delivery. |
| Accessibility | Make the workflow understandable and reproducible without hiding prerequisites or costs. |
| Reciprocity | Give upstream maintainers visible credit and return useful, reproducible improvements. |

**Success is measured by verified capability coverage and reproducible handoffs, not repository count.** The ultimate acceptance milestone is an original playable game generated through a complete, independently verified workflow. That milestone is aspirational, not a claim of current readiness. Feature expansion remains paused while already-discovered source components and narrowly scoped independent alternatives are qualified. The [reproducible workflow evidence](docs/WORKFLOW_REPRODUCTION.md) records two independent Godot runs with byte-identical original diagnostic assets, six starter smoke passes, validated narrative and negative checks. These are bounded tests, not human playtest or generative-model acceptance. The [production qualification](docs/PRODUCTION_QUALIFICATION.md) records repeatable original Blender UV and four-map material bakes, a bounded two-bone retarget test, fixed-step Godot replay and byte-identical commit-pinned source ZIPs. These are not general-purpose runtime or distribution acceptance. The [North Star reassessment](docs/NORTH_STAR_QUALIFICATION.md) prioritizes remaining acceptance gaps over source counts, with engine-input and data-pack evidence, physics/navigation benchmark methods and configurable accessible controls. The [Godot closure qualification](docs/GODOT_CLOSURE_QUALIFICATION.md) isolates and corrects the original 2D starter’s PCK node-identity drift, records engine-dispatched keyboard/controller and restart checks, and measures original seeded physics/navigation workloads. The [delivery and recovery qualification](docs/GODOT_DELIVERY_RECOVERY.md) adds isolated persistent-state restoration, malformed-save and process-interruption checks, plus reproducible embedded-PCK Linux x86-64 test executable exports using a derived local editor template. The [official release and representative gameplay qualification](docs/GODOT_RELEASE_PERFORMANCE.md) now verifies two byte-identical unmodified official-template Linux x86-64 release executables and 2,160 measured integrated headless gameplay ticks across two actor tiers. Physical/human input, production save integration, other platforms, target rendering budgets and clean-machine distribution remain distinct gates. The [capability coverage audit](docs/CAPABILITY_COVERAGE.md) maps all 351 references from 116 upstream repositories to 16 lifecycle domains and identifies evidence gaps; the counts measure source coverage, not operational readiness.

## Quick start

Install Git and Python 3.10 or newer. Select an independently installed engine only when you are ready to run it: Godot 4, Unity 6, Unreal Engine 5.6, Bevy (Rust/Cargo), or Node/npm and a browser for Phaser/Three.js. FFmpeg, Blender, Aseprite and uv are optional, depending on the workflow.

### 1. Verify the source checkout

```sh
git clone --recurse-submodules https://github.com/Knapp-Kevin/game-builder-deluxe.git
cd game-builder-deluxe
python pipelines/bootstrap.py --strict
python pipelines/audit_licenses.py
python pipelines/create_project.py --list
```

Expected: the bootstrap reports no missing required tools or submodule mismatches, the license audit reports `"status": "pass"`, and the starter list contains the engine IDs below. Bootstrap is a local prerequisite and source-pin check, not an engine installation or MCP activation command. If submodules were omitted, use `git submodule update --init --recursive`.

### 2. Create a standalone project

Run **one** of the following commands with a new destination outside the orchestrator checkout. Each copies only tracked original starter source; it does not download dependencies, install engines or overwrite existing projects.

```sh
python pipelines/create_project.py --engine godot-2d --output ../my-godot-game
python pipelines/create_project.py --engine godot-hd2d --output ../my-hd2d-game
python pipelines/create_project.py --engine godot-3d --output ../my-3d-game
python pipelines/create_project.py --engine unity --output ../my-unity-game
python pipelines/create_project.py --engine unreal --output ../my-unreal-game
python pipelines/create_project.py --engine bevy --output ../my-bevy-game
python pipelines/create_project.py --engine phaser --output ../my-phaser-game
python pipelines/create_project.py --engine threejs --output ../my-three-game
```

Success: the command reports the selected starter, destination, copied file count and recorded qualification status. Open the generated project's README for its engine-specific setup and playtest steps. No API key or generated assets are needed to create the source project. This is not automatic generation of a complete game.

### 3. Optional: run a verified starter smoke test

For a Godot 2D project with Godot on PATH:

```sh
godot --path ../my-godot-game
godot --headless --path ../my-godot-game -- --smoke
```

Close the interactive prototype before starting the headless command. Use arrow keys to move the green player to the gold goal. The deterministic headless check should print `PLAYTEST PASS` and exit zero; it tests movement and goal detection, not human or visual acceptance. For the other engines, follow the generated README and the [engine qualification table](#choose-an-engine).

## Choose an engine

| Engine | Starter projects | Verification | Agent control |
|---|---|---|---|
| **Godot 4** | [2D](templates/2d-top-down), [HD-2D](templates/hd-2d), [3D](templates/3d-prototype) | 3/3 headless playtests; 2D PCK and official-template one-file Linux x86-64 byte reproducibility; synthetic input/restart, diagnostic persistence and integrated CPU baseline; visual/physical-device, clean-machine and other platforms pending | Pinned Godot MCP; scene-wiring smoke passed |
| **Unity 6** | [3D C# project](templates/unity-3d) | Batch build/player harness fixture-tested; editor acceptance pending | Original scene planner + qualification MCP; live editor held |
| **Unreal Engine 5.6** | [3D C++ project](templates/unreal-3d) | UBT/map/game harness fixture-tested; native execution pending | Original scene planner + qualification MCP; [Epic MIT skills](external/unreal-engine-skills) (reference only); live editor MCP held |
| **Bevy 0.18.1** | [2D Rust project](templates/bevy-2d) | ECS gameplay and graphical compile passed; visual run pending | Bounded reference, gameplay and headless ECS scene controls verified |
| **Phaser 3** | [2D browser project](templates/phaser-2d) | Headless Chromium playtest passed; human/mobile review pending | Source-first agent workflow |
| **Three.js** | [3D browser project](templates/threejs-3d) | Headless Chromium playtest passed; human/mobile review pending | Source-first workflow; raw DevTools MCP held |

See [engine coverage](docs/ENGINE_STARTERS.md) for versions, evidence and acceptance gates, and [component inventory](#component-inventory) for qualified upstream source routes by engine.

## Standout upstream projects

These are our editorial gold-standard **candidates**: projects we consider especially valuable in their respective capability layers, based on the evidence below. Recognition is not a license exception, a universal ranking or a runtime certification. Thank you to the maintainers whose work makes this ecosystem possible.

| Upstream project | Why it stands out | Verified evidence and boundary |
|---|---|---|
| [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A) | **Standout for breadth.** An advanced, multi-engine game-generation framework with agent skills, task pipelines, geometry, motion, audio and VFX tooling. | Extensive isolated Apache-2.0 source selections across five engine adapter families, pipelines, agent skills, model wrappers, motion and asset operators, geometry/GLB helpers, metrics, Real2Sim numeric geometry/render sources, synthetic mesh fixture, thin engine CLI forwarding scripts, original Godot jump helper and regression/terrain/VFX harness source; exact scope in the [inventory](#component-inventory). Source-only; unresolved shader and motion attribution tracked in [upstream #121](https://github.com/OpenDCAI/GameFactory-3A/issues/121). All seven held shader blobs traced to their original VFX addition; original material rights remain unverified. No end-to-end GameFactory runtime claim. |
| [Sculta](https://github.com/wrong-nebula/sculta) | **Standout for procedural 3D.** Text-driven geometry, CLI/MCP and GLB export complement traditional DCC tools. | Bounded native generation of three original watertight props, MCP handshake and Godot GLB import passed; CLI/MCP, language/core, Python, WASM binding, benchmark, grammar, skill, FEM, sheet geometry, server Rust source, goal planner, rigid assembly and print regression test scopes pinned; ISO tolerance-table, print implementation/profile and core test-fixture provenance and whole distribution held; [CAD/print clarification #1001](https://github.com/wrong-nebula/sculta/issues/1001). |
| [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) | **Standout for pixel art.** Dedicated sprite, animation and tileset workflows. | Bounded pixel-perfect CLI export and Godot texture import passed; MIT GIF exporter, palette (including derivative color-conversion notice), cel, layer, utility-tool, 3D shape-editing, animation timeline, canvas, reusable editor controls, image-effect dialogs and MIT rotation shaders pinned, mixed-license editor external. |
| [Vecto3d](https://github.com/lakshaybhushan/vecto3d) | **Standout for SVG-to-3D authoring.** Extrusion, material and geometry controls and export workflow make it a useful 3D asset reference. | MIT library, controls, previews, editing, forms, hooks, editor page, layouts, recording-result modal and stylesheet pinned (exact shadcn and Magic UI MIT notices retained); shared UI/brand graphics provenance, media and full application/runtime remain held; [UI provenance clarification #43](https://github.com/lakshaybhushan/vecto3d/issues/43). |
| [Ludo CLI](https://github.com/Ludo-AI/ludo-cli) | Broad asset pipeline guidance, including sprite analysis, packing, engine exports and separately licensed cloud generation. | MIT historical v0.1.10 Gitlink plus current skill/OpenAPI references; current mixed codec code, media and service execution remain held. |
| [Kokoro](https://github.com/hexgrad/kokoro) | **Standout for lightweight local speech.** A practical NPC dialogue building block. | Bounded CPU speech generation and Godot WAV import passed; isolated Apache-2.0 source only, voice/model rights separate. |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | **Standout for 3D representation.** Image-to-3D, PBR and O-Voxel conversion provide a promising asset pipeline. | MIT model, O-Voxel and conversion-example source scopes and upstream notices verified; GPU/model and runtime qualification pending. |
| [Chatterbox](https://github.com/resemble-ai/chatterbox) | **Standout for expressive speech.** A promising source reference for original NPC performances using appropriately licensed, consented voices. | All 61 Python source files at the verified pin are referenced: five standalone MIT scopes and one isolated mixed MIT/Apache-2.0 selection covering S3Gen, TTS/voice conversion, training, helpers and examples. Original grants retained. Distribution, weights, voices, dependencies, sample media and runtime remain held. |
| [Sonic Rift](https://github.com/Knapp-Kevin/sonic-rift) | **Standout for multi-engine audio authoring.** Combines voice, soundscape, transcription and local speech API workflow design. | Three isolated Apache-2.0 source scopes; own Windows-first alpha, optional engine/model rights and runtime separately qualified. |
| [Agent Sprite Forge](https://github.com/0x0funky/agent-sprite-forge) and [Aseprite MCP](https://github.com/diivi/aseprite-mcp) | Complementary generation, cleanup and pixel-level editing workflows. | Exact MIT source Gitlinks; editor and runtime requirements remain separate. |
| [Godot MCP](https://github.com/Coding-Solo/godot-mcp) | Practical agent-to-engine workflow for the Godot starter family. | Pinned MIT source and bounded orchestrator qualification; three Godot starter headless playtests passed. |
| [Coplay Unity MCP](https://github.com/CoplayDev/unity-mcp) | **Standout Unity agent bridge candidate.** Server architecture and editor tooling. | MIT server wheel source inventory verified; separately licensed Unity editor package excluded. No live editor acceptance. |
| [Awesome Gamedev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Broad game-development method coverage and routing guidance. | Historical Apache-2.0 v1.0.0 isolated source with author NOTICE; no automatic skill installation. |
| [DCC Buddy](https://github.com/dcc-mcp/dcc-mcp-core) ([Blender](https://github.com/dcc-mcp/dcc-mcp-blender), [Unity](https://github.com/dcc-mcp/dcc-mcp-unity), [Unreal](https://github.com/dcc-mcp/dcc-mcp-unreal)) | Cross-editor action/protocol approach and native DCC integrations. | Historical MIT Core and Blender Gitlinks, scoped Core Python, Blender/Unity wheel inventories, Unreal native C++ and five Unreal domain-skill scopes. Full distribution, compatible runtime and peer-authentication acceptance held. |

Newly admitted [Ink](https://github.com/inkle/ink) and [LDtk](https://github.com/deepnight/ldtk) offer established narrative-state and structured level-definition designs respectively; [Skillz](https://github.com/Knapp-Kevin/skillz) contributes independent authored narrative and usability methods. These scopes are inert references, not executable acceptance. Explore the [full upstream research matrix](RESEARCH_MATRIX.md) for direct repository links, exact revisions, verified licenses and additional candidates. The [component admission register](docs/COMPONENT_ADMISSION.md) records explicit source and runtime dispositions; the [manifest](manifest.json) is the machine-readable registry.

## Component inventory

The toolkit is grouped by game-development task, not by repository size or the order in which we discovered it. The entries below link directly to upstream maintainers. Consult the [manifest](manifest.json), [MIT source lock](source-packages.lock.json), [isolated source lock](isolated-source-packages.lock.json) and [component admission register](docs/COMPONENT_ADMISSION.md) for exact pins, file hashes, notices and qualification restrictions.

**Independent alternatives:** [Radix Primitives](https://github.com/radix-ui/primitives) supplies two verified MIT source scopes for accessible labels and selects; [Khronos PBR Neutral](https://github.com/KhronosGroup/ToneMapping) supplies an isolated Apache-2.0 GLSL tone-mapping reference. These address parts of the held Vecto3d UI and GameFactory VFX capability without using their unresolved code. [JSCAD](https://github.com/jscad/OpenJSCAD.org) supplies verified MIT geometry expansion/offset source with historical CSG attribution; [smclib](https://github.com/jaroslsv/smclib) supplies user-defined statistical tolerance and assembly-clearance analysis; [Kiri:Moto](https://github.com/GridSpace/grid-apps) supplies generic print-configuration and user-supplied profile conversion source. No ISO tolerance tables, manufacturer profiles or certified settings are admitted. [VatBaker](https://github.com/fuqunaga/VatBaker) supplies MIT Unity VAT shaders; [Godot screen-space shaders](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/screen_space_shaders/shaders) supply MIT screen effects; [WebGPU SPH](https://github.com/MehdiSaffar/webgpu-sph) and [Sebastian Lague Fluid-Sim](https://github.com/SebLague/Fluid-Sim) supply MIT fluid simulation references with exact derivative attribution; [jeantimex/fluid](https://github.com/jeantimex/fluid) adds the bounded 2D WebGPU SPH shader directory, excluding 3D FLIP and unresolved FXAA code. [Fluid-Sim](https://github.com/SebLague/Fluid-Sim) also provides a historical Unity 3D SPH compute scope, and [Harrison Martin MPM](https://github.com/harri665/MPM) provides independent OpenGL and WebGPU 3D MLS-MPM/APIC shader scopes. [WaterBall](https://github.com/matsuoka-601/WaterBall) adds a verified MIT 3D WebGPU MLS-MPM solver with Niall TL’s exact original MIT notice; [libfluid](https://github.com/lukedan/libfluid) adds isolated Apache-2.0 MAC grid and PIC/FLIP/APIC step orchestration references, not its full pressure solver or runnable FLIP system; [Blub](https://github.com/Wumpf/blub) adds the MIT conservative hull voxelization shaders for moving fluid boundaries. Further fluid provenance work is deferred by owner direction: Trinity’s PRNG, Blub’s pressure/rendering shaders, libfluid’s remaining pressure/meshing sources and jeantimex’s 3D FLIP/FXAA sources remain held. FXAA remains held: the original Ronacher BSD-3-Clause grant is verified, but the Geeks3D antecedent is not. These are alternatives to blocked capabilities, not engine or visual parity. Upstream clarification windows and alternative boundaries are tracked in the [referral guide](docs/EXTERNAL_REFERRALS.md#upstream-clarification-window-and-independent-alternatives). No new runtime enabled.

**Verified source inventory (December 31, 2026):** 15 MIT Gitlinks in `external/`, 2 isolated Apache-2.0 Gitlinks, 223 scoped MIT source/package references, and 106 isolated Apache-2.0 source references: 78 earlier scopes (2 Kokoro, 1 Chatterbox, 3 Sonic Rift, 1 Khronos shader, 2 libfluid and 69 GameFactory-3A scopes covering 1006 unique GameFactory files), plus five grammar, material, localization and accessibility scopes, four glTF validation/auditing scopes, five balance, telemetry and provenance scopes, two benchmarking scopes, ten crowd, spatial audio, texture and environment-lighting scopes, one in-toto attestation-model scope, and one OpenABF UV parameterization scope. There are also 5 isolated BSD-3-Clause source references (Tracy instrumentation headers, three NVIDIA Blast destruction scopes, and jfxr sound parameter helpers). Scoped references are offline inventories, not extra Gitlinks, copied packages, binaries or installed dependencies. The locks are authoritative when counts change.

| Game-development layer | Upstream toolkit | Admitted boundary and practical use |
|---|---|---|
| **Planning, narrative and routing** | [Awesome Gamedev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills), [Narrative Skills](https://github.com/bladecoder/narrative-skills), [Godot Skills](https://github.com/vl4dt/godot-skills), [Game/Web3D skills](https://github.com/j4flmao/agent-skills), [Scenario Skills](https://github.com/scenario-labs/skills), [Agent Game Forge](https://github.com/0x0funky/agent-game-forge) | MIT reference Gitlinks; isolated Apache-2.0 router v1.0.0 and standalone IDE source. No automatic skill installation, service access or activation. |
| **Multi-stage generation** | [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A) | Isolated Apache-2.0 skills, pipelines, common tooling, geometry, object/scene/motion dispatchers, model adapters, VFX, engine source and regression-test selections; exact MIT derivative notices retained for TRELLIS/O-Voxel. Full repo/runtime, external asset catalogue and motion-fetch wrappers, vendored WorldMirror and scene wrappers, model acquisition, unresolved shaders and Puppeteer motion sources held. |
| **2D art, pixel sprites and vectors** | [Agent Sprite Forge](https://github.com/0x0funky/agent-sprite-forge), [Aseprite MCP](https://github.com/diivi/aseprite-mcp), [Pixelorama](https://github.com/Orama-Interactive/Pixelorama), [GodSVG](https://github.com/MewPurPur/GodSVG) | MIT Gitlinks for sprite forge/Aseprite; scoped MIT GIF exporter, palette, cel/layer models, utility tools, 3D shape editing, timeline/canvas workflows, curve/gradient and other editor controls, effect dialogs, rotation shaders, preferences and menu source, and vector source. Pixelorama external CLI export and Godot texture import were verified; editor distributions and asset rights separate. |
| **3D creation and cleanup** | [Sculta](https://github.com/wrong-nebula/sculta), [TRELLIS.2 / O-Voxel](https://github.com/microsoft/TRELLIS.2), [Vecto3d](https://github.com/lakshaybhushan/vecto3d), [Blender Skills](https://github.com/arjun988/blender-skills), [Blender Open MCP](https://github.com/dhakalnirajan/blender-open-mcp) | Scoped MIT Python/Rust/geometry/model source, Vecto3d SVG extrusion/preview/editing controls, and MIT Blender tool Gitlinks. Sculta external CLI/MCP and GLB handoff verified; TRELLIS.2 model/GPU and Vecto3d runtime not qualified. Blender remains a separate installation. |
| **Asset generation and post-processing guidance** | [Ludo CLI](https://github.com/Ludo-AI/ludo-cli) | Historical MIT CLI Gitlink at v0.1.10; current skill and OpenAPI documentation source-locked. Current full CLI/codecs, hosted service and runtime remain unqualified. |
| **Audio and dialogue** | [Kokoro](https://github.com/hexgrad/kokoro), [Chatterbox](https://github.com/resemble-ai/chatterbox), [Sonic Rift](https://github.com/Knapp-Kevin/sonic-rift) | Isolated Apache-2.0 Kokoro Python/JS, Chatterbox complete 61-file Python source inventory (MIT and isolated mixed MIT/Apache-2.0); Sonic Rift soundscape, engine adapter and local API source; MIT Chatterbox model/encoder scopes. External CPU Kokoro speech and Godot WAV import verified; no voices, weights or new runtime bundled. |
| **Image and video generation** | [Optic Rift](https://github.com/Knapp-Kevin/optic-rift) | Evaluation only: local-first creative studio candidate; owner-controlled Apache-2.0 publication pending. No source or model/runtime admission. |
| **Narrative and dialogue logic** | [Ink](https://github.com/inkle/ink), [Skillz](https://github.com/Knapp-Kevin/skillz) | MIT Ink C# runtime source (35 files); authored Skillz character motivation and scene-gap audit methods (14 files). Source references only; no compiler/runtime or automatic skill activation. |
| **Level design and tilemap definitions** | [LDtk](https://github.com/deepnight/ldtk) | Seven-file MIT Haxe level definition scope (entities, layers, tilesets, auto-layer rules). No editor/assets or runtime. |
| **First-run experience and playtest review** | [Skillz](https://github.com/Knapp-Kevin/skillz) | MIT seven-file first-run experience validator method reference. No automatic execution, feedback or source modification. |
| **Skeletal animation** | [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) | MIT current 15-file animation interface scope and matched historical 0.8.0 implementation/header scopes (14 files). Historical sampling/blending only; current IK implementation held, no mixed-version runtime. |
| **Physics and character controllers** | [Jolt Physics](https://github.com/jrouwe/JoltPhysics) | MIT 47-file rigid body, physical/virtual character and broadphase source inventory; no native engine, assets or runtime. |
| **NPC intelligence** | [llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT 12-file simple-chat and grammar examples; structured local dialogue reference only, no model weights or inference backend. |
| **Navigation** | [EasyStar.js](https://github.com/prettymuchbryce/easystarjs) | Three-file MIT asynchronous A* grid source; heap dependency and runtime not qualified. Recast is a separately licensed external evaluation route. |
| **Asset optimization and interchange** | [glTF Transform](https://github.com/donmccurdy/glTF-Transform) | MIT 38-file IO, asset properties, meshopt marshaling, quantization and GPU instancing source references. No codec implementation, full functions package, runtime or model assets. [OpenABF](https://github.com/educelab/OpenABF) adds 20 isolated Apache-2.0 UV flattening/chart packing headers; native dependencies and execution excluded. |
| **Behavior trees** | [Beehave](https://github.com/bitbrain/beehave), [LimboAI](https://github.com/limbonaut/limboai), [BehaviorTree.CPP](https://github.com/BehaviorTree/BehaviorTree.CPP) | MIT 193-file node, task, control and decorator source references for Godot and native C++; no plugin or runtime enabled. |
| **Procedural world generation** | [FastNoiseLite](https://github.com/Auburn/FastNoiseLite), [DeBroglie](https://github.com/BorisTheBrave/DeBroglie) | MIT nine language/shader noise scopes and three C# constraint-generation scopes (52 files); no editor, dependency or asset installation. |
| **Multiplayer networking** | [Colyseus](https://github.com/colyseus/colyseus), [Colyseus Schema](https://github.com/colyseus/schema), [ENet](https://github.com/lsalzman/enet) | MIT room, matchmaking, transport, serialization and protocol source/header references; schema encoding provenance and full runtimes held. No networking enabled. |
| **Automated gameplay testing** | [gdUnit4](https://github.com/MikeSchulze/gdUnit4), [GUT](https://github.com/bitwes/Gut), [Colyseus testing](https://github.com/colyseus/colyseus) | MIT runner, discovery, execution, assertion, fuzzing, CLI, mock and multiplayer test/load harness references. No editor tests, load generation or gameplay acceptance claimed. |
| **Quest design and procedural text** | [Quest Manager](https://github.com/Rubonnek/quest-manager), [Tracery](https://github.com/galaxykate/tracery) | MIT quest-state/debugger scope and isolated Apache-2.0 grammar source selection. Supports authored quest structures and procedural text patterns; not a validated autonomous quest generator. |
| **Abilities, inventory and crafting** | [Godot Gameplay Systems](https://github.com/OctoD/godot-gameplay-systems), [Expresso Bits Inventory System](https://github.com/expressobits/inventory-system) | MIT ability/attribute, equipment, inventory, test, loot, constraints and crafting source; no example art, Godot C++ dependencies or live plugin. |
| **Shaders and material graphs** | [WebGL Noise](https://github.com/ashima/webgl-noise), [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) | MIT GLSL noise source and isolated Apache-2.0 material graph/document core; no shader runtime or viewer. |
| **Accessibility and localization** | [AccessKit](https://github.com/AccessKit/accesskit), [Fluent](https://github.com/projectfluent/fluent.js), [Godot Wild Jam Accessibility Scripts](https://github.com/GodotWildJam/gwj-accessibility-scripts) | Isolated Apache-2.0 accessibility schema (Chromium BSD and kurbo MIT notices retained), localization bundle and syntax source; MIT 14-file config-backed rebind/mute/volume/settings UI scope. Single-binding only; no installed plugin, bundled artwork, screen-reader or localized game acceptance. |
| **Packaging and distribution** | [butler](https://github.com/itchio/butler), [Archiver](https://github.com/archiverjs/node-archiver) | MIT CLI and ZIP/TAR entry metadata sources; fixed timestamps, ordering and modes require explicit controls. Existing Git source archive repeated byte-identically and extracted Godot starter passed; the original 2D Godot 4.8 PCK now repeats byte-identically following explicit node-ID stabilization. See [closure evidence](docs/GODOT_CLOSURE_QUALIFICATION.md) for untreated control and fixed-engine-pack results. The derived-editor diagnostic is superseded for this route by two byte-identical [official-template Linux x86-64 release exports](docs/GODOT_RELEASE_PERFORMANCE.md) and same-host standalone launch. Clean-machine checks, other platforms and distribution remain unqualified; no binaries, credentials or publishing. |
| **Player input and control remapping** | [Maaack's Input Remapping](https://github.com/Maaack/Godot-Input-Remapping) | MIT action binding and remapping menu node source; icon artwork and plugin installer excluded, no live input acceptance. |
| **Save games and persistent state** | [SaveKit](https://github.com/fernforestgames/godot-savekit) | MIT JSON/binary serialization, reflection and persistence source; upstream runtime not activated. Original isolated Godot JSON checkpoint diagnostics cover cross-process restore, malformed input, backup fallback and interrupted rename; not a production save implementation or general security acceptance. |
| **Texture atlases and sprite packing** | [Rect Packer](https://github.com/kryptan/rect_packer), [Free Texture Packer Core](https://github.com/odrick/free-tex-packer-core) | MIT skyline packing, rectangle math, filters and image utility source. MaxRects provenance and exporter templates held; no assets or codec runtime. |
| **Formal asset validation** | [Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator), [glTF Asset Auditor](https://github.com/KhronosGroup/gltf-asset-auditor) | Isolated Apache-2.0 validation rule, data-access and requirements/metrics source references; attributed geometry, format and guideline sources held. No conformance or runtime claim. |
| **Game audio playback** | [PixiJS Sound](https://github.com/pixijs/sound) | MIT HTMLAudio, WebAudio, interfaces and utility scopes; credited reverb source grant unresolved, no audio assets or runtime. |
| **Responsive game interface layout and profiling** | [Yoga](https://github.com/facebook/yoga), [Tracy](https://github.com/wolfpld/tracy) | MIT flexbox layout core and isolated BSD-3-Clause CPU/GPU instrumentation headers; no profiling client/server, native build or live capture. |
| **Balance, progression and economy experiments** | [Mesa](https://github.com/projectmesa/mesa) | Isolated Apache-2.0 event and discrete-space simulation source; model design and balance validation remain project-specific. |
| **Cinematic sequencing and tweening** | [Phantom Camera](https://github.com/ramokz/phantom-camera), [Motion Canvas](https://github.com/motion-canvas/motion-canvas), [Tween.js](https://github.com/tweenjs/tween.js/tree/eb07dd2012862269e652129230a71baa4d3608ae) | MIT camera resources, core/host/manager sources (historical Godot attribution verified), timeline scheduling and historical v25 easing/tween source; PRNG and later curve sources held. |
| **Mod interoperability** | [MonoMod](https://github.com/MonoMod/MonoMod), [Harmony](https://github.com/pardeike/Harmony), [HarmonyX](https://github.com/BepInEx/HarmonyX) | MIT managed import/export, reflection registration and bounded public patching interface sources; no mod loading, process patching or hosted service activation. [Godot Mod Loader](https://github.com/GodotModding/godot-mod-loader) and [mod.io](https://github.com/modio/modio-sdk) remain external evaluation routes. |
| **Gameplay replay and debugging** | [Godot Demo Recorder](https://github.com/jfmherokiller/godot-demo-recorder), [netfox](https://github.com/foxssake/netfox) | MIT recording/state traces plus 16 snapshot and rollback files; existing starter fixed-step replay passed twice and changed input diverged at tick 140. Engine-dispatched synthetic keyboard, D-pad and axis events, scene reload and interrupted-process fresh restart verified on the 2D starter; see [measured results](docs/GODOT_CLOSURE_QUALIFICATION.md). Persistent restoration separately tested in an isolated original fixture; production starter remains stateless. No upstream replay or network runtime activated; no general determinism or physical-input claim. |
| **Telemetry and instrumentation** | [OpenTelemetry JS](https://github.com/open-telemetry/opentelemetry-js) | Isolated Apache-2.0 trace and metric API references; no data collection/export enabled. |
| **Asset provenance** | [C2PA Rust SDK](https://github.com/contentauth/c2pa-rs), [in-toto](https://github.com/in-toto/in-toto) | Isolated five-file dual MIT/Apache-2.0 asset and assertion metadata selection plus six Apache-2.0 layout/link/attestation model files; no signing, trust verification or runtime enabled. |
| **Animation retargeting and procedural motion** | [GameFXAI Reverse Animate Anything](https://github.com/GameFXAI/reverse-animate-anything) | MIT humanoid/creature retargeting, IK, foot planting, pose constraints and motion refinement source; [UniVRM](https://github.com/vrm-c/UniVRM) control-rig source also admitted; local Blender two-bone matched-axis rotation retarget repeated on original different-length rigs; no shipped rigs, clips, models, general retargeter or animation export claim. |
| **Branching narrative and dialogue** | [Yarn Spinner](https://github.com/YarnSpinnerTool/YarnSpinner) | MIT saliency, types, markup, compiler visitors and control-flow analysis source; full compiler/runtime and authored content excluded. |
| **Terrain generation and region editing** | [Voxel Tools](https://github.com/Zylann/godot_voxel), [Terrain3D](https://github.com/TokisanGames/Terrain3D) | MIT simple/multipass voxel generator, heightmap import, region and object utilities; vendor sources and shaders with unresolved attribution excluded. |
| **Destructible environments and fracture authoring** | [NVIDIA Blast](https://github.com/NVIDIAGameWorks/Blast) | Isolated BSD-3-Clause low-level destruction source, API and selected fracture authoring interfaces; native dependencies, incomplete cutout grant and mixed authoring implementation held. |
| **Performance benchmarking** | [Google Benchmark](https://github.com/google/benchmark), [Godot Benchmarks](https://github.com/godotengine/godot-benchmarks) | Isolated Apache-2.0 benchmark API and measurement source; MIT physics/navigation workload source (32 files) for engine-specific baseline design. Supplemental scenes, meshes, icons, engine extensions and upstream runtime execution excluded. [Original seeded Godot workloads](docs/GODOT_CLOSURE_QUALIFICATION.md) measure batch latency/throughput; the [integrated arena benchmark](docs/GODOT_RELEASE_PERFORMANCE.md) records deterministic 32/128-actor mixed gameplay CPU timing, engine memory and outliers across six runs. Not cross-engine, rendered frame-rate or release budgets. |
| **Facial animation, expression and lip sync** | [Three-VRM](https://github.com/pixiv/three-vrm), [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | MIT expression, gaze, mouth-shape, animation timing and exporter source; speech recognizers, avatars, models, clips and audio excluded. |
| **Navigation meshes and crowd simulation** | [Recast Navigation JS](https://github.com/isaac-mason/recast-navigation-js), [RVO2](https://github.com/snape/RVO2) | MIT JS navmesh/crowd wrappers and isolated Apache-2.0 reciprocal-velocity obstacle source; Zlib Recast binary/WASM, mixed-license documentation and runtime held. |
| **Lighting, weather and volumetric controls** | [TCA Weather System](https://github.com/kS222138/TCA_Weather_System), [Filament](https://github.com/google/filament) | MIT weather/season/precipitation scripts and resources plus isolated Apache-2.0 fog material wiring; volumetric shader implementation and runtime held. |
| **Spatial audio and procedural SFX** | [Resonance Audio](https://github.com/resonance-audio/resonance-audio), [jfxr](https://github.com/ttencate/jfxr), [Tone.js](https://github.com/Tonejs/Tone.js) | Isolated Apache-2.0 spatial graph/API, BSD-3-Clause SFX parameter/WAV helpers and MIT oscillator/envelope source; synthesis/PRNG antecedents and native runtime held, no audio generated. |
| **Mesh-map baking, environment-light baking and texture tooling** | [Filament cmgen](https://github.com/google/filament/tree/main/tools/cmgen), [DirectXTex](https://github.com/microsoft/DirectXTex), [Basis Universal](https://github.com/BinomialLLC/basis_universal), [TextureCraft](https://github.com/thepixopik/texturecraft) | Isolated Apache-2.0 IBL CLI and texture containers, MIT texture loaders and 67 mesh-map/cage/ray-tracing/settings files under TextureCraft’s MIT option. Existing Blender UV and four-map diagnostic baking passed twice; TextureCraft runtime, complex PBR/UV acceptance, compression/native dependencies, assets and proprietary branding excluded. |
| **Godot** | [Godot MCP](https://github.com/Coding-Solo/godot-mcp) | MIT Gitlink; bounded MCP and starter scene wiring verified. |
| **Unity** | [Coplay Unity MCP](https://github.com/CoplayDev/unity-mcp), [Unity Agent Client](https://github.com/nuskey8/UnityAgentClient), [DCC Buddy Unity](https://github.com/dcc-mcp/dcc-mcp-unity) | MIT server/editor source or wheel inventories; editor/runtime packages and live MCP acceptance held. Original Unity starter and staged scene-control are available. |
| **Unreal** | [Epic Unreal Engine Skills](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin), [DCC Buddy Unreal](https://github.com/dcc-mcp/dcc-mcp-unreal) | MIT skills Gitlink and scoped native C++/five domain-skill inventories; official engine MCP and full editor plugin remain independently licensed and held for live qualification. |
| **Bevy and web** | [Bevy Buddy](https://github.com/Blackjack200/mcp-bevy-buddy), [Three.js DevTools MCP](https://github.com/DmitriyGolub/threejs-devtools-mcp) | MIT Gitlinks, raw upstream runtimes held. Original Bevy reference/ECS controls available; Phaser and Three.js use original web starters. |
| **Cross-editor foundation** | [DCC Buddy Core](https://github.com/dcc-mcp/dcc-mcp-core), [DCC Buddy Blender](https://github.com/dcc-mcp/dcc-mcp-blender) | Historical MIT Gitlinks and newer scoped Python/wheel source records only; historical pins are not compatible runtime partners. Authentication and full runtime/dependencies remain held. |

[Optic Rift](https://github.com/Knapp-Kevin/optic-rift) is an evaluation-only candidate for local-first image/video workflows; 49 frontend, native-core and Python worker sources preliminarily inventoried, but the reviewed upstream pin lacks a controlling license. The owner-selected Apache-2.0 license-only patch is prepared as an exact owner-controlled publication candidate (tree `9eb57b8`); required preflight/CI and independent review gates must be satisfied before publication. No source or runtime admission and no validated video-generation model. [Resource2Skill](https://github.com/microsoft/Resource2Skill/tree/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866/domains/blender) provides an inert MIT Blender-domain skill distillation, metadata and retrieval reference (11 files); its in-process bpy and arbitrary-code MCP route is not activated, and the generated skill corpus and assets remain excluded. Other previously evaluated candidates, including Media Production Skills, external engine runtimes, rejected UnrealMCP and incompatible GPL-backed bridges, are recorded in the [research matrix](RESEARCH_MATRIX.md). Source admission does not authorize executing upstream code or connecting to commercial APIs. No full GameFactory Gitlink, voices, model weights, wheel archives, proprietary engine runtime, external assets or nonpermissive vendor code are bundled. The [admission register](docs/COMPONENT_ADMISSION.md) preserves exact exclusions and historical decisions.

### Choose the best lawful tool, not just the bundled tool

The admission gate governs what this repository can include or activate; it does not rank tools by license. If a separately licensed tool is demonstrably better suited to a project requirement, identify the benefit and point the developer or agent to its official source, documentation, license and authorized installation or service channel. Apache-2.0 and BSD-3-Clause are permissive licenses; their isolated-source treatment here is a repository policy, not a judgment about capability.

- **Admitted source**: consult the pinned references and use only separately qualified workflows.
- **External tool**: for example, [Blender](https://www.blender.org/download/) for full DCC editing, [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) for native pixel editing, or licensed [Unity](https://unity.com/download) and [Unreal](https://www.unrealengine.com/) installations when their engine features are needed. Obtain and use them separately under their own terms, with explicit user approval where installation, execution, credentials or cost is involved.
- **Held or unclear provenance**: reference upstream documentation for evaluation or seek clarification; do not recommend copying, executing or redistributing the held material as if rights or security acceptance were established. A stronger capability is not a license or runtime exception.

Record the selected route, why it is preferable, prerequisites, applicable rights and evidence, and any user approval needed. Use official APIs/CLI/file handoffs where independently authorized and qualified; do not import restricted source into the MIT tree. See the [external referral guide](docs/EXTERNAL_REFERRALS.md) for capability-specific upstream routes, the [agent routing contract](AGENTS.md) and [admission register](docs/COMPONENT_ADMISSION.md).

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
| Creative workflows | [Scenario Skills](external/scenario-skills), [Ludo CLI](https://github.com/Ludo-AI/ludo-cli) | Historical inert MIT CLI Gitlink and current skill/API references; current CLI/runtime held and service features require user authorization and credentials |
| Local sprite export, procedural 3D and NPC speech | [External adapters](docs/EXTERNAL_ADAPTERS.md) | Pixelorama, Sculta and Kokoro; bounded Linux/Godot handoff passed, external only |
| Game-engine and story methods | [Godot Skills](external/godot-skills), [Narrative Skills](external/narrative-skills), [game/Web3D references](external/game-web3d-skills) | MIT pinned reference-only; historical method restrictions, no automatic installation |
| Standalone authoring IDE reference | [Agent Game Forge](isolated/agent-game-forge) | Isolated Apache-2.0 source only; not installed or activated |
| Branching narrative | [Narrative fixture](templates/narrative/harbor.json) | Structural validation with `pipelines/validate_narrative.py` |
| Additional candidates | [Research extension](docs/ADDITIONAL_RESEARCH.md) | Further candidates and admission gates |

## Connect your agent

Choose an explicitly supported route in the [engine-control guide](docs/ENGINE_CONTROL.md) or [scene-control guide](docs/SCENE_CONTROL.md). The generator supports Claude Code, Codex and Cursor; it rejects held raw upstream Bevy and Three.js routes. For example, build the Godot MCP server from its audited Gitlink. The commands below install dependencies in the upstream checkout and build its local server; review the dependency lock before running them.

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

The original dependency-free Bevy reference MCP is available with an explicit examples directory. For Unity and Unreal, separate qualification and staged scene MCP configurations require a trusted editor executable or explicit scene output as specified in their guides; these are not general-purpose live editor controllers. The [engine-control guide](docs/ENGINE_CONTROL.md) adds verified Bevy headless ECS state/movement/reset and one-shot Unity/Unreal qualification MCPs. Raw Bevy Buddy, Three.js DevTools and live Unity/Unreal editor bridges remain held pending security and native acceptance. See [engine qualification](docs/ENGINE_QUALIFICATION.md) for evidence and binding commands. Other tools need upstream-specific setup. [BYOK connector templates](connectors/) are disabled placeholders and do not assert that a provider has an official MCP endpoint.

## Native engine qualification

Run the [native qualification harness](docs/NATIVE_ENGINE_QUALIFICATION.md) in a fresh external project with explicitly supplied engine tools. It records commands, source hashes, exit codes, markers and log hashes. Bevy is verified headlessly; Unity and Unreal remain pending native execution.

## Portable scene control

The [common scene contract](docs/SCENE_CONTROL.md) supports primitive spawning, transform, deletion and serialization in a real headless Bevy ECS session and identical staged Unity/Unreal scene plans. Native editor imports are implemented but still awaiting execution.

## Validate assets

```sh
python pipelines/validate_assets.py assets/2d --require-alpha
python pipelines/validate_assets.py assets/3d --max-triangles 100000
```

Use your own asset paths. PNG validation checks chunk integrity, decoded scanline size, dimensions and explicit alpha-channel presence for supported non-interlaced 8-bit images. GLB validation checks its structure, buffer bounds and triangle-list counts. These are bounded structural checks, not complete glTF conformance tests, mesh topology, alpha-content or visual quality analysis.

Generated art and model weights are not automatically MIT-licensed. Preserve provenance, attribution and usage rights for each output.

## Architecture and verification

See the [architecture index](ARCHITECTURE_INDEX.md), [governance](GOVERNANCE.md), [security policy](SECURITY.md), [maintainer roster](MAINTAINERS.md) and [repository preparation actions](docs/repository-preparation.md). Kevin Knapp is the accountable owner, private vulnerability reporting is enabled and only main is supported. Native Qortara lifecycle verification has not been established; no governance seal is claimed.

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

See [initial qualification](docs/QUALIFICATION.md), [engine starters](docs/ENGINE_STARTERS.md), [native engine qualification](docs/NATIVE_ENGINE_QUALIFICATION.md), [external adapters](docs/EXTERNAL_ADAPTERS.md) and the [current admission register](docs/COMPONENT_ADMISSION.md) for observed results, limitations and remaining acceptance gates. The initial record is historical, not the current component inventory. Root-source and nested-license screening does not establish complete transitive dependency or asset rights.

## Licensing and contribution

Original orchestration code and starter projects are released under the [MIT License](LICENSE). The pinned upstream sources retain their own terms; see [third-party notices](THIRD_PARTY_NOTICES.md) and the [research matrix](RESEARCH_MATRIX.md).

GPL/AGPL code, incompatible Unity package source, and Ludo CLI’s out-of-allowlist/unclear test assets are excluded from the bundled Gitlinks. External engines, locally installed dependencies, hosted services and generated assets remain independently licensed. Review and opt into any provider costs before use.

We commit to responsible downstream participation: preserve attribution and license notices, recognize valuable upstream work, and prepare reproducible bug reports, documentation corrections, regression tests, interoperability findings and generally useful fixes for upstream review. Prefer fixes upstream over unnecessary forks. Public communications, issues, comments and pull requests on third-party repositories require explicit owner approval before submission; draft locally first. See [governance](GOVERNANCE.md#upstream-reciprocity).

To propose a tool, use the [repository issue tracker](https://github.com/Knapp-Kevin/game-builder-deluxe/issues) with its exact source revision, license evidence, differentiated capability, runtime prerequisites and a reproducible acceptance test. Targeted discovery is open for differentiated game-development capabilities; source-only qualification and strict licensing remain mandatory. Feature development and runtime expansion remain paused. Prefer a small proven integration over a large collection of unqualified repositories.
