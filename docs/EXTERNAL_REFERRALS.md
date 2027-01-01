# Capability-first external referrals

Game Builder Deluxe helps users and agents choose the strongest appropriate game-building toolkit. A source admission decision is not a capability ranking. The routes below cover already evaluated components only; no new integration, dependency, install or runtime activation is implied.

## Choose the route

1. Establish the project's specific requirement and compare it with the admitted, qualified route. Prefer an external tool when its distinct capability is needed, not merely because it is popular.
2. Cite the upstream source and controlling terms; verify the exact intended release, dependency, asset/model rights and distribution obligations before use. The [research matrix](../RESEARCH_MATRIX.md), [admission register](COMPONENT_ADMISSION.md) and pinned [manifest](../manifest.json) record the evidence and holds.
3. Give the user the official acquisition or documentation channel and a compatible alternative. Use a separately installed tool or service; get authorization before installation, execution, credentials, data transfer or cost. Keep any integration within the existing approved boundary.
4. Record the choice, rationale, version, license, prerequisites, authorization and actual validation evidence in the project handoff. Never copy restricted code or promote a held bridge on the strength of this referral.

Apache-2.0 and BSD-3-Clause are permissive, but are isolated here by policy. Copyleft or commercial terms may permit independent use under their conditions; a separate process is not a blanket exemption from license obligations. A mixed or unresolved source tree is not licensed by inference from its root. No referral authorizes executing held source or using an unverified asset.

## Existing upstream routes

| When the project needs more than the current bounded route | Official upstream channel | Status and permitted next step |
|---|---|---|
| Interactive pixel painting, animation and tilesets beyond sprite generation and PNG scaling | [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) / [releases](https://github.com/Orama-Interactive/Pixelorama/releases) | Separate editor. MIT scoped source including effect dialogs, verified OmniScale/cleanEdge rotation shader provenance and source-level preferences/menu controls, mixed full tree (including GPL installer code); CLI export and Godot handoff passed at the pin. User may independently obtain a suitable release after reviewing distribution terms; interactive editor acceptance is not established. [Bounded adapter](EXTERNAL_ADAPTERS.md#pixelorama-pixel-art-export). |
| Rigging, animation editing, topology, UV and scene authoring beyond procedural GLB generation | [Blender official downloads](https://www.blender.org/download/) | Separate GPL application, not bundled. Use its official editor and the approved Blender workflow; separately verify any addon. The [GPL Blender MCP](https://github.com/ahujasid/mcp-for-blender) is evaluation-only here: no source bundling, no binding or execution until its distinct runtime/security gate is cleared. |
| Deterministic parametric geometry instead of manual modeling | [Sculta](https://github.com/wrong-nebula/sculta) | Bounded CLI/MCP and GLB handoff verified; 15 approved source scopes admitted, including WASM Rust bindings, benchmark, grammar, skill, FEM, sheet geometry, server source, goal planner, rigid assembly and print regression tests. ISO table provenance holds CAD source/tests; print implementation/profiles and core test fixtures require further provenance review. Whole distribution/assets and transitive terms not cleared. [CAD/print clarification #1001](https://github.com/wrong-nebula/sculta/issues/1001). Use the documented separately installed, pinned route only with authorizations. [Adapter](EXTERNAL_ADAPTERS.md#sculta-procedural-3d). |
| Unity native rendering, animation, asset import or editor tooling beyond the staged scene contract | [Unity official download](https://unity.com/download); [Coplay Unity MCP](https://github.com/CoplayDev/unity-mcp) | Independent editor under Unity terms; use its native workflow, not the held live MCP. Server source references do not qualify editor packages, authentication or execution. [Engine qualification](ENGINE_QUALIFICATION.md). |
| Unreal native editor, Blueprint, rendering or VFX beyond staged scene plans | [Unreal Engine](https://www.unrealengine.com/); [Epic skills](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) | Independent licensed editor. Refer to official editor documentation and native workflow under applicable Epic terms; official MCP and DCC Buddy live plugin are not enabled or accepted. [Native engine qualification](NATIVE_ENGINE_QUALIFICATION.md). |
| Local NPC speech beyond prerecorded or manually authored audio | [Kokoro source](https://github.com/hexgrad/kokoro); [publisher model](https://huggingface.co/hexgrad/Kokoro-82M) | Isolated Apache-2.0 source; bounded CPU/WAV handoff verified. Model card declaration is not a standalone model license; voice and dependency rights need review. No automatic fetch or voice data bundled. [Adapter](EXTERNAL_ADAPTERS.md#kokoro-local-speech). |
| Multi-engine voice selection, soundscape authoring and local speech/transcription service beyond a single TTS adapter | [Sonic Rift](https://github.com/Knapp-Kevin/sonic-rift) / [releases](https://github.com/Knapp-Kevin/sonic-rift/releases) | Apache-2.0 isolated engine adapters, soundscape and local API source; Windows-first alpha. Optional provider/model licenses, voice consent, dependency and local API security must be independently cleared before use. No automatic install, API activation or model download. |
| Expressive voice generation beyond simple preset speech | [Chatterbox](https://github.com/resemble-ai/chatterbox) | All 61 Python files at the pinned revision are source-locked: five MIT scopes and one isolated mixed MIT/Apache-2.0 selection. Distribution, dependency runtime, demo audio, voice/model rights and execution remain held. Use only authorized voices and separately qualified acquisition/runtime paths; source locks do not grant execution. |
| Local image/video editing and capability-based model discovery beyond image asset processing | [Optic Rift](https://github.com/Knapp-Kevin/optic-rift) | Evaluation only. Owner-selected Apache-2.0 patch bound to exact candidate tree `9eb57b8`, but no controlling LICENSE at unchanged main. Owner-controlled publication requires registered actor (if an agent), applicable preflight/CI and distinct review. No source admission, validated video model or runtime approval; recheck effective license and exact source boundaries. |
| Image-to-3D model generation beyond deterministic geometry | [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | Scoped MIT source only; model/GPU runtime, weight rights and native dependencies require independent clearance before use. Evaluation referral, not a runtime recommendation. |
| SVG authoring beyond pixel workflows | [GodSVG](https://github.com/MewPurPur/GodSVG) | Scoped MIT vector source; full editor includes separate font notices outside the admission allowlist. Refer to official source for evaluation; verify distribution and runtime before execution. |
| Cross-engine generation, geometry, motion and VFX workflow designs beyond individual tool routes | [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A) | 69 isolated Apache-2.0 source selections (1006 files), including independent geometry/GLB helpers, metrics, Real2Sim geometry/render sources, synthetic mesh fixture, 20 thin engine CLI forwarding scripts (not installers), original Godot jump helper and regression/terrain/VFX harness source; consult admitted boundaries for workflow design only. Full runtime, model/media assets, external catalogue and motion-fetch wrappers, vendored WorldMirror/scene model wrappers, unresolved shaders and Puppeteer-derived exporter held. [Upstream clarification](https://github.com/OpenDCAI/GameFactory-3A/issues/121); All seven held shader blobs remain unchanged from their first introduction; the companion dataset executor license does not clear underlying UE material rights. Do not execute or redistribute held materials. |
| SVG-to-3D extrusion, material and preview authoring beyond direct geometry scripts | [Vecto3d](https://github.com/lakshaybhushan/vecto3d) | Ten inert MIT source scopes including editor page, layouts, recording-result modal and stylesheet with historical shadcn and Magic UI MIT attribution; shared UI/brand graphics provenance, full application, media and runtime held. [UI provenance clarification #43](https://github.com/lakshaybhushan/vecto3d/issues/43). Consult the pinned code for evaluation; independently qualify dependencies and assets before using the official application. |
| Cloud-assisted game ideation or asset generation beyond local workflows | [Ludo CLI](https://github.com/Ludo-AI/ludo-cli), [existing BYOK connector templates](../connectors/) | Evaluate service through official publisher channels under service terms and separately licensed outputs; Historical MIT Ludo CLI v0.1.10 is pinned as an inert Gitlink, plus current skill and published OpenAPI references; the current full CLI, codecs, assets and runtime remain held. Do not install the skill or invoke the documented API from this admission. No cloud calls, credentials, installation or cost without explicit authorization. |

The conditions are capability-based routing judgments, not performance benchmarks or a declaration that one project universally outperforms another. For every other held component (including unqualified DCC Buddy bridges and model runtimes), consult the admission register before making an execution recommendation. Preserve the existing feature freeze and license gate.

## Upstream clarification window and independent alternatives

Owner-approved on December 30, 2026. Calendar-day milestones use the original request date (Eastern time); no response is a hold, not implicit permission. Review/prepare one owner-approved follow-up at day 7; defer blocked material at day 14; mark indefinitely deferred at day 30 if unanswered. Reopen on sufficient provenance evidence. Do not wait to qualify independent alternatives.

| Request | Status verified Dec 31, 2026 | Day 7 (review) | Day 14 (defer if unresolved) | Day 30 (indefinite deferral) |
|---|---|---|---|---|
| [Sculta #1001](https://github.com/wrong-nebula/sculta/issues/1001) | Open; 0 comments | Jan 6, 2027 | Jan 13, 2027 | Jan 29, 2027 |
| [Vecto3d #43](https://github.com/lakshaybhushan/vecto3d/issues/43) | Open; 0 comments | Jan 6, 2027 | Jan 13, 2027 | Jan 29, 2027 |
| [GameFactory #121](https://github.com/OpenDCAI/GameFactory-3A/issues/121) | Open; 0 comments | Jan 6, 2027 | Jan 13, 2027 | Jan 29, 2027 |

| Blocked capability | Independent source route | Boundary |
|---|---|---|
| Vecto3d shared UI | [Radix Primitives label and select](https://github.com/radix-ui/primitives/tree/c86dc05ec93f24ef1a1475d551124abd7335365a/packages/react) | Complete MIT source subtrees, six files, for accessible form controls; not branded icons or complete UI replacement. Slider held for cited ISC implementation without exact LICENSE. React and Radix dependencies require separate qualification. |
| GameFactory tonemapping | [Khronos PBR Neutral GLSL](https://github.com/KhronosGroup/ToneMapping/blob/180b1a7bddec33f73fe41712a2963cc3ad8e5547/PBR_Neutral/pbrNeutral.glsl) | Isolated Apache-2.0 shader source; not UE FilmToneMap parity, fluid simulation, screen effects or VAT. Linear Rec. 709 input/output; engine port and visual tests are not qualified. |
| Sculta clearance | [JSCAD](https://github.com/jscad/OpenJSCAD.org/tree/c0c34d0e6db988acb19b00fd7eef389c9cfbced9/packages/modeling/src/operations/expansions) | Complete 17-file MIT expansion/offset scope admitted with exact historical CSG notices. Not ISO fit classes, certified tolerances or manufacturer profiles. |
| GameFactory VAT | [VatBaker shader source](https://github.com/fuqunaga/VatBaker/tree/9c5f1ca35200557d45df855f60e7b89105cbb7e2/Packages/ga.fuquna.vatbaker/Shader) | Six-file MIT shader scope (three shaders and metadata). Unity built-in shader dependencies external; no baked textures, sample models or UE material parity. |
| GameFactory screen effects | [Godot screen shaders](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/screen_space_shaders/shaders) | Eleven MIT shader sources plus UID sidecars; no demo art. Film grain/vignette texture inputs require independent rights. |
| GameFactory fluid | [WebGPU SPH](https://github.com/MehdiSaffar/webgpu-sph/tree/2fa3c0dfac5022becca64c43733ece47f9130c52/src/lib/GPUSimulation), [Fluid-Sim Unity compute](https://github.com/SebLague/Fluid-Sim/tree/2713e8a14fa7e38f0c2e027075c92ee2eeee53f2/Assets/Scripts/Sim%202D/Compute) | Two MIT WGSL/TS files and six MIT historical HLSL/compute/metadata files; exact Lague derivative notice retained. 2D particle SPH rather than UE fluid material parity. WebGPU/Unity and supporting code unqualified. |

| Sculta statistical tolerance and fit | [smclib](https://github.com/jaroslsv/smclib/tree/695764a9da3883d68ffcd4a142c2d711239beeb6/src/smclib) | Four-file MIT statistical uncertainty and bore/pin/sleeve clearance scope with user-provided dimensions and distributions. Python 3.14+, NumPy, SciPy and Matplotlib; no ISO tables or certified tolerances. Experimental sandbox and undocumented module are inert. |
| Sculta print profile configuration | [Kiri:Moto](https://github.com/GridSpace/grid-apps/tree/d138275bbe9d4e4030d8cb8b2dcf66607da9295a/src/kiri/app/conf) | Four-file MIT generic settings and user-supplied Prusa INI conversion scope; vendor device profiles, slicer, device runtime and output validation excluded. |
| GameFactory 2D fluid shader alternative | [jeantimex/fluid](https://github.com/jeantimex/fluid/tree/9daf3ae2add7dedc3eadcc10da5e4a44ef1b771f/src/sph/2d/webgpu/shaders) | Eleven MIT WGSL sources with historical Lague and David Li notices; no 3D FLIP or FXAA. David Li full shader scope remains held; WebGPU host unqualified. |

| GameFactory 3D fluid alternatives | [Fluid-Sim historical Unity 3D compute](https://github.com/SebLague/Fluid-Sim/tree/2713e8a14fa7e38f0c2e027075c92ee2eeee53f2/Assets/Scripts/Sim%203D/Compute), [Harrison Martin MPM](https://github.com/harri665/MPM/tree/c8db8260fbb90c0c6266e56bf946e63adcfe0a89) | Six MIT Unity compute/include/metadata files and two complete six-file MIT OpenGL/WebGPU shader directories. 3D SPH and MLS-MPM/APIC, not PIC/FLIP or Unreal material parity. Hosts, GPU execution and dependencies remain unqualified. |
| FXAA provenance | [Ronacher original](https://github.com/mitsuhiko/webgl-meincraft/blob/d1248270012e76ac92311c804c1c83c6438260d2/assets/shaders/fxaa.glsl), [glsl-fxaa](https://github.com/mattdesl/glsl-fxaa/tree/6cf589554e182fc50ef8ec962e4550184cf4c940) | Evaluation only: exact BSD-3-Clause Ronacher root and MIT downstream comparator verified, but Geeks3D FXAA v2 antecedent unresolved. Later NVIDIA FXAA 3.11 grants cannot retroactively establish rights to this earlier version. No FXAA source redistribution or activation. |

| Additional 3D fluid source | [WaterBall MLS-MPM](https://github.com/matsuoka-601/WaterBall/tree/94130dced92b083ece104ff8fbaf559949d86635/mls-mpm) | Eight MIT files with exact historical Niall TL MIT notice; WebGPU host, renderer and project dependencies unqualified. |
| MAC grid reference | [libfluid](https://github.com/lukedan/libfluid/tree/cb78d82a34b3d01d3278ef39274a0b4ce72bcde8) | Isolated Apache-2.0 seven-file selection over complete source/header partitions. MAC grid, PIC/FLIP/APIC step orchestration, source and spatial-hash definitions; exact cited Shiokaze file header retained. Pressure solver, mesher, third-party submodule and runtime held. |
| Trinity / Blub | [Trinity](https://github.com/jamportz/Trinity/tree/a019599f4ab7a8de7b6d138fc87093e53b6d6424), [Blub](https://github.com/Wumpf/blub/tree/939f346cf3a8e2173834d46fe6979ae42a0d4cc2) | Trinity RNG from Hachisuka and an earlier forum remains held; Blub pressure code references Zlib-licensed gpu-fluid and unlicensed comparator, and renderer cites external tables. Blub’s separate two-file conservative-hull voxelization directory is MIT source-only; no other shader adoption or activation. |

All routes remain source-reference or evaluation-only. No adoption of restrictive source, runtime installation, replacement implementation, public follow-up or feature expansion authorized by this record.

**Owner-directed fluid provenance deferral (December 31, 2026):** Trinity PRNG, Blub pressure/screenspace/volume shaders, remaining libfluid solver/mesher, jeantimex 3D FLIP and FXAA remain held. Existing admitted scopes and the GameFactory clarification calendar remain unchanged; reopen on new credible evidence. No follow-up posted.

**Skill distillation reference:** [Resource2Skill Blender domain](https://github.com/microsoft/Resource2Skill/tree/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866/domains/blender) offers metadata, selection and distillation patterns. All 11 files are locked MIT source-only; do not invoke its direct in-process bpy arbitrary-code server or ingest generated skills/media. Existing external Blender runtime boundaries remain mandatory.

## Targeted lifecycle discovery referrals (2026-12-31)

| Capability | Source | Disposition |
|---|---|---|
| Narrative state and branching dialogue | [Ink](https://github.com/inkle/ink/tree/4011b8c0a01828c61dd2331613c1038a3a5f294b/ink-engine-runtime) | 35-file MIT source lock; compiler/runtime and engine bindings external and unqualified. |
| Original character, narrative consistency, first-run quality | [Skillz](https://github.com/Knapp-Kevin/skillz/tree/994c1d3ca0a1d207b29026a148b175ae70f14434/skills/authored) | Three exact package-local MIT references, no automatic skill loading, execution or feedback. |
| Structured level definitions | [LDtk](https://github.com/deepnight/ldtk/tree/2b7b5512f2f88fa281cb6492debbb26ead7838d4/src/electron.renderer/data/def) | Seven MIT source files; full editor and assets external. |
| Navigation / native prototyping | [Recast](https://github.com/recastnavigation/recastnavigation), [raylib](https://github.com/raysan5/raylib) | Zlib outside strict bundling allowlist. Consult official source and acquisition routes independently if appropriate; no install, source admission or runtime certification. |
| Native audio | [miniaudio](https://github.com/mackron/miniaudio) | Unlicense/MIT-0 outside current allowlist. Official external evaluation only. |

Other new root-license-screened leads are in the research matrix. No feature work, runtime activation or license exceptions.

## Five-layer source reference routes (2026-12-31)

| Capability | Source | Boundary |
|---|---|---|
| Skeletal animation | [ozz-animation 0.8.0](https://github.com/guillaumeblanc/ozz-animation/tree/4866bf95cf2bcbd53db04be9f6c75b3dff3c8d22), [current headers](https://github.com/guillaumeblanc/ozz-animation/tree/744eb9d99f606eda849acb0b1204f7a3dc20bca1/include/ozz/animation/runtime) | Historical matched source/headers and current interfaces; do not mix versions or enable unqualified modern IK/runtime. |
| Physics | [Jolt Physics](https://github.com/jrouwe/JoltPhysics/tree/294d99a680c085d9afcd398a8e38c84854e249eb/Jolt/Physics) | Bounded Body, Character, BroadPhase MIT source only; native engine and assets separate. |
| NPC intelligence | [llama.cpp](https://github.com/ggml-org/llama.cpp/tree/ffb7903aa2c2712de3d93f150581302a0ab1b04b) | Chat and grammar source patterns, no model acquisition or activation; independent model rights, hardware and runtime review required. |
| Grid navigation | [EasyStar.js](https://github.com/prettymuchbryce/easystarjs/tree/10615147add3af46f76a5d86ee7b7e7bebf83ac5/src) | MIT A* source only; use official separate acquisition and dependency review if runtime is eventually authorized. Recast external only. |
| Optimization and interchange | [glTF Transform](https://github.com/donmccurdy/glTF-Transform/tree/18cd42c548ffce8b7697fada34bd334816a86c33) | Five MIT scopes for interchange, meshopt wrapper, quantization and instancing; no codec or complete functions package cleared. |

Reference-only routes are not installed, loaded, or automatically executed.

## Four-layer source reference routes (2026-12-31)

| Capability | Upstream routes | Boundary |
|---|---|---|
| Behavior trees | [Beehave](https://github.com/bitbrain/beehave), [LimboAI](https://github.com/limbonaut/limboai), [BehaviorTree.CPP](https://github.com/BehaviorTree/BehaviorTree.CPP) | MIT nodes and tasks, controls/decorators only. Separate native and engine compatibility review required. |
| Procedural generation | [FastNoiseLite](https://github.com/Auburn/FastNoiseLite), [DeBroglie](https://github.com/BorisTheBrave/DeBroglie), [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) | First two have scoped MIT locks; third is provenance/reference only, not admitted. |
| Networking | [Colyseus](https://github.com/colyseus/colyseus), [Schema](https://github.com/colyseus/schema), [ENet](https://github.com/lsalzman/enet) | Selected MIT locks; no server, socket, schema encoding, native ENet implementation or dependencies activated. |
| Automated tests | [gdUnit4](https://github.com/MikeSchulze/gdUnit4), [GUT](https://github.com/bitwes/Gut), [Colyseus](https://github.com/colyseus/colyseus) | MIT scoped references; runner/editor and load testing separate. iv4xr-framework is a research-only lead without a controlling license. |

Exact pins and exclusions are in the research matrix and admission register. No automatic execution.

## Six-layer scoped routes (2026-12-31)

| Capability | Upstream routes | Boundary |
|---|---|---|
| Quest / procedural text | [Quest Manager](https://github.com/Rubonnek/quest-manager), [Tracery](https://github.com/galaxykate/tracery) | Quest state and grammar references only; not a complete quest generator. |
| Abilities and inventory | [Godot Gameplay Systems](https://github.com/OctoD/godot-gameplay-systems), [Expresso Bits Inventory](https://github.com/expressobits/inventory-system) | MIT scoped source only; game assets, editor plugins and native dependencies excluded. |
| Shaders/materials | [WebGL Noise](https://github.com/ashima/webgl-noise), [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) | MIT GLSL and isolated Apache-2.0 material core; native libraries and viewer external. |
| Accessibility/localization | [AccessKit](https://github.com/AccessKit/accesskit), [Fluent](https://github.com/projectfluent/fluent.js) | Isolated source only; no platform adapters or CLDR language negotiation. i18next is held for provenance. |
| Packaging | [butler](https://github.com/itchio/butler), [Electron Packager](https://github.com/electron/packager) | Butler MIT CLI references only; independently licensed acquisition of Electron Packager is an external referral (BSD-2-Clause outside allowlist). No binary, signing, upload or service execution. |

Exact pins and source bounds in the research matrix and admission records.

## Player experience and asset QA source routes (2026-12-31)

| Capability | Upstream routes | Boundary |
|---|---|---|
| Input and save state | [Input Remapping](https://github.com/Maaack/Godot-Input-Remapping), [SaveKit](https://github.com/fernforestgames/godot-savekit) | MIT pinned source; plugin and editor acceptance separate, no asset or save trust assumption. |
| Atlas packing | [Rect Packer](https://github.com/kryptan/rect_packer), [Free Texture Packer](https://github.com/odrick/free-tex-packer-core) | MIT skyline and bounded helpers; disputed packers and exporters held; no codec installation. |
| glTF quality | [glTF Validator](https://github.com/KhronosGroup/glTF-Validator), [Asset Auditor](https://github.com/KhronosGroup/gltf-asset-auditor) | Isolated Apache-2.0 validation scopes; official distribution separately licensed/qualified, no live validation performed. |
| Playback | [PixiJS Sound](https://github.com/pixijs/sound) | MIT playback and interface references only; derivative reverb license file absent. |
| UI and profiling | [Yoga](https://github.com/facebook/yoga), [Tracy](https://github.com/wolfpld/tracy) | MIT layout core and isolated BSD-3-Clause instrumentation headers; standalone native dependency/security review required. |

See research matrix and admission register for exact pins and exclusions.

## Lifecycle and asset provenance routes (2026-12-31)

| Capability | Official upstream | Boundary |
|---|---|---|
| Balance, progression and economy experimentation | [Mesa](https://github.com/projectmesa/mesa) | Isolated Apache event and discrete-space references; game-specific economic and progression model still needs design and qualification. |
| Cinematic sequencing and tweening | [Phantom Camera](https://github.com/ramokz/phantom-camera), [Motion Canvas](https://github.com/motion-canvas/motion-canvas), [Tween.js](https://github.com/tweenjs/tween.js) | MIT resource, camera/host/manager and orchestration sources; Tween.js v25 source only; separate upstream licensing and runtime qualification for later source and engine integration. |
| Mod interoperability | [MonoMod](https://github.com/MonoMod/MonoMod), [Godot Mod Loader](https://github.com/GodotModding/godot-mod-loader), [Harmony](https://github.com/pardeike/Harmony), [HarmonyX](https://github.com/BepInEx/HarmonyX), [mod.io SDK](https://github.com/modio/modio-sdk) | MonoMod attributes/reflection and bounded Harmony/HarmonyX public patching sources admitted. Remaining routes require independent acquisition under their own terms and separate review; never automatically run untrusted mods, patch processes or contact hosted APIs. |
| Gameplay replay | [Godot Demo Recorder](https://github.com/jfmherokiller/godot-demo-recorder) | MIT source-only recording and state trace; no deterministic gameplay acceptance. |
| Telemetry | [OpenTelemetry JS](https://github.com/open-telemetry/opentelemetry-js) | Isolated Apache API references; no instrumentation deployment, collection or export. |
| Asset provenance | [C2PA Rust SDK](https://github.com/contentauth/c2pa-rs) | Isolated dual-grant Apache/MIT selection; [in-toto](https://github.com/in-toto/in-toto) adds isolated Apache-2.0 attestation layout/link models. Trust, signing, validation and input media remain separate. |

See research matrix and admission register for exact pins and exclusions.

## Animation, narrative, terrain, destruction and benchmarking routes (2026-12-31)

| Capability | Upstream | Boundary |
|---|---|---|
| Retargeting and procedural animation | [GameFXAI Reverse Animate Anything](https://github.com/GameFXAI/reverse-animate-anything), [UniVRM](https://github.com/vrm-c/UniVRM), [THREE.IK](https://github.com/jsantell/THREE.IK) | MIT GameFXAI retarget/IK and UniVRM control-rig source only; THREE.IK and remaining UniVRM source held for external attribution. No clips, media, model weights or native/Node runtime. |
| Branching dialogue | [Yarn Spinner](https://github.com/YarnSpinnerTool/YarnSpinner) | MIT conditional content, markup and compiler reference; full compiler, grammar generator, runtime and game-specific narrative excluded. |
| Terrain generation | [Voxel Tools](https://github.com/Zylann/godot_voxel), [Terrain3D](https://github.com/TokisanGames/Terrain3D) | MIT selected generator/import/region sources; native plugin, terrain assets and third-party shaders/algorithms outside qualification. |
| Destruction | [NVIDIA Blast](https://github.com/NVIDIAGameWorks/Blast) | Isolated BSD-3-Clause low-level and authoring-interface sources; one incomplete cutout header, full mixed authoring tree, binaries and dependencies held. |
| Performance benchmarks | [Google Benchmark](https://github.com/google/benchmark), [nanobench](https://github.com/martinus/nanobench) | Isolated Apache-2.0 public API and bounded measurement source; nanobench external attribution held. No measured result or deployed benchmark runner. |

See research matrix and admission register for exact pins and exclusions.

## Facial motion, navigation, environment, spatial audio and texture routes (2026-12-31)

| Capability | Upstream | Boundary |
|---|---|---|
| Facial expressions and lip sync | [Three-VRM](https://github.com/pixiv/three-vrm), [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync), [TalkingHead](https://github.com/met4citizen/TalkingHead) | MIT scoped expression/gaze and mouth-shape/timing/export code only; no avatars, models, clips or speech recognizer. TalkingHead attribution unresolved. |
| Navmeshes and crowds | [Recast Navigation JS](https://github.com/isaac-mason/recast-navigation-js), [RVO2](https://github.com/snape/RVO2), [Recast Navigation](https://github.com/recastnavigation/recastnavigation) | MIT wrapper and isolated Apache crowd sources; Zlib native Recast externally licensed, mixed CC-BY-SA header excluded. No WASM/native runtime. |
| Lighting, volumetric parameters and weather | [TCA Weather System](https://github.com/kS222138/TCA_Weather_System), [Filament](https://github.com/google/filament), [Sky3D](https://github.com/TokisanGames/Sky3D), [postprocessing](https://github.com/pmndrs/postprocessing) | MIT controllers/resources and isolated Apache fog/IBL source, no raymarch shaders or verified weather/lighting output. Sky3D attribution and Zlib postprocessing held. |
| Spatial audio and procedural SFX | [Resonance Audio](https://github.com/resonance-audio/resonance-audio), [jfxr](https://github.com/ttencate/jfxr), [ZzFX](https://github.com/KilledByAPixel/ZzFX), [jsfxr](https://github.com/chr15m/jsfxr) | Isolated Apache spatial graph and BSD-3-Clause procedural parameter/WAV helpers; sound renderer and PRNG held; [Tone.js](https://github.com/Tonejs/Tone.js) MIT oscillator/envelope references admitted, no audio assets or sound output. ZzFX and Unlicense jsfxr external routes only. |
| Baking and texture tooling | [Filament cmgen](https://github.com/google/filament/tree/main/tools/cmgen), [DirectXTex](https://github.com/microsoft/DirectXTex), [Basis Universal](https://github.com/BinomialLLC/basis_universal), [xatlas](https://github.com/jpcy/xatlas), [FidelityFX CACAO](https://github.com/GPUOpen-Effects/FidelityFX-CACAO) | Isolated Apache IBL CLI and texture containers plus MIT texture loaders; [TextureCraft](https://github.com/thepixopik/texturecraft) adds MIT-selected mesh-map, cage and tracing sources; full PBR/AO baking runtime, compression and unresolved shader/UV provenance held. |

See research matrix and admission register for exact pins and exclusions.

Full PBR/UV baking remains a gap: use the separately acquired [Blender baking workflow](https://docs.blender.org/manual/en/latest/render/cycles/baking.html) under upstream terms; [PolyBake](https://github.com/metarex21/PolyBake) remains unadmitted pending bounded-source review. See the [capability coverage audit](CAPABILITY_COVERAGE.md).

Targeted alternatives: [TextureCraft](https://github.com/thepixopik/texturecraft/tree/9608a4cbe4c87ed0b47a45bce414396a52cf696c) source-only selected scopes; never acquire vendor or brand assets via this admission. [UVAtlas](https://github.com/microsoft/UVAtlas/tree/3a7eaedb26dec6c1a5b5321692b6da2a6902cd4c) is archived MIT with unresolved implementation algorithm attribution; evaluation only. [DirectXMesh](https://github.com/microsoft/DirectXMesh/tree/e7265b13be07af36f1d2bbf5e3260ac9b610bb62) exact MIT root; full source attribution review remains open. [Material Painter](https://github.com/alla2001/material-painter/tree/f176e6c7d86779d0f944482c11346d772a2291b3) GPL-3.0, no source admission; independent upstream acquisition under applicable terms only, subject to dependency and security review. Blender remains the existing independently installed bake route.

Five-priority follow-up: [OpenABF](https://github.com/educelab/OpenABF/tree/6a314139fd48d1c13a90baa200ebd706e014b31c) isolated Apache-2.0 UV headers, paper references retained; no Eigen, generated amalgamation, vendor or logo. TextureCraft typed bake settings augment the three admitted mesh-map scopes. [netfox](https://github.com/foxssake/netfox/tree/339830e360bb7bda1c5ff4641471f2b91bc690b0) MIT property snapshot and rollback scopes, no network activation. [Archiver](https://github.com/archiverjs/node-archiver/tree/52d1d349dfa2bf17956ecab56f477736688a9c5e) MIT source library, requires explicit metadata/order and reviewed external ZIP/TAR dependencies; no automatic reproducibility claim. [repro-zipfile](https://github.com/drivendataorg/repro-zipfile/tree/b9345becaf8750216338bb793e1d13902c5834c6) MIT plus PSF-2.0-derived Python code outside strict allowlist; independent referral only. Three-VRM extra humanoid source held because cited VRM specification controlling grant not recovered; three-ws-retarget Apache source entry points refer to missing monorepo implementation. Older Godot Replayer mixed art/addon boundary remains held. Existing Blender and Godot tests, plus commit-pinned Git archive, cover bounded outputs without new runtime activation; see [production qualification](PRODUCTION_QUALIFICATION.md).

North Star reassessment: official [Godot Benchmarks](https://github.com/godotengine/godot-benchmarks/tree/ff8e67af1eac6054f011ee7137163b64bd0bf7fb) MIT physics/navigation workload references only; supplemental assets and engine extensions not admitted. [Godot Wild Jam accessible options](https://github.com/GodotWildJam/gwj-accessibility-scripts/tree/2d530660167af47b3fd85ec9097ac80d292c4010) MIT source-only configuration, mute/volume/settings/rebind nodes, no plugin or fonts. No GodotInputRecorder use until controlling grant established; Godot Input Helper mixed addon held. [godot-ci](https://github.com/abarichello/godot-ci/tree/22a1d65c9eeb61b560cf3b1782a0c8d553d54333) external evaluation only, MIT root; network downloads and publish routes require separate approval. Use separately installed trusted Godot for local pack export; no export template installation or publishing approved. See [qualification and priorities](NORTH_STAR_QUALIFICATION.md).


## Character-specific referral candidates

These supplemental research referrals are not admitted components, evaluated runtime integrations or purchasing recommendations. Use [character production](CHARACTER_PRODUCTION.md) to compare source/adapt, generic generation and specialized human tools with the project's cost ceiling and rights. Choose the smallest executable, lawful route; document exact prerequisites before promising a run.

| Need | Official research channel | Boundary |
|---|---|---|
| Specialized human character creation and facial motion | [MetaHuman Creator](https://www.metahuman.com/create), [mesh-based identity](https://dev.epicgames.com/documentation/en-us/metahuman/from-mesh), [audio-driven animation](https://dev.epicgames.com/documentation/en-us/metahuman/audio-driven-animation) | Separately licensed native authoring environment; check [current terms](https://www.metahuman.com/license), account/cloud processing and export prerequisites. Authoring choice does not qualify the Unreal shipping engine or establish cross-engine fidelity. |
| Portrait-based human authoring | [Character Creator Headshot](https://www.reallusion.com/character-creator/headshot/) | Commercial external research only; trial/export restrictions and all costs must be checked for exact release. Not a zero-cost delivery route unless required functionality and outputs are demonstrably available without charge. |
| Rich audio-driven facial animation | [NVIDIA Audio2Face-3D](https://github.com/NVIDIA/Audio2Face-3D) | Inspect exact SDK, weights, asset/data and runtime licenses separately; no integration or execution approved. |
| Professionally authored garments and other finished assets | [Fab](https://www.fab.com/), [Fab license summary](https://www.fab.com/eula), [Sketchfab](https://sketchfab.com/), [Blender](https://www.blender.org/) | External asset catalogue, not a built-in library. Review the actual per-asset grant/cost, source format, compatibility and processing restrictions; select free, permitted routes for zero-cost briefs. Inspect source files and attribution after authorized manual acquisition; sign-in walls are blockers, not permission to bypass. Prefer local fitting and adaptation of suitable authored geometry before new construction. A listing, free price or advertised license is not an intake, fit or source-admission pass. No new marketplace/MCP or automatic download binding. |

Existing holds on GameFactory asset catalogues and motion acquisition, unqualified vendor code, editor-control and third-party runtime routes remain unchanged. Do not embed proprietary garments, model/voice data or beneficiary material in the reference repository.

## Zero-cost non-wardrobe asset libraries

Use the [sample qualification and intake method](ZERO_COST_ASSET_LIBRARY_QUALIFICATION.md) for realistic props, lighting, general PBR textures, HUD icons, nonmusical sound effects, coordinated sprites and animation leads. Poly Haven and ambientCG passed a shared Blender import/render/GLB round-trip; one attributed Game-icons.net icon and one individually CC0 Commons sound passed their format-adaptation checks. The [Kenney/Quaternius follow-up](KENNEY_QUATERNIUS_QUALIFICATION.md) now records free CC0 archive intake, 231 individual tile parity checks against both atlases, 100 audio decodes and gain-corrected conversions, 43 source clips per variant and nine independent-rig retarget clips verified in native Godot playback; contact, realistic human, and interactive visual qualification remain open. Verify rights and exact sample suitability independently, preserve original/derivative hashes and attribution, and perform project-specific visual and target-engine acceptance. No new automatic asset catalogue, acquisition route, source admission or runtime.
