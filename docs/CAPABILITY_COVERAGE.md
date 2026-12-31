# North Star capability coverage audit

**As of December 31, 2026.** Compared the full pinned source registry with the game-development lifecycle. Baseline 331 references; follow-up 339 references across 109 distinct normalized upstream repositories: 213 MIT scopes, 104 isolated Apache-2.0 scopes, 5 isolated BSD-3-Clause scopes and 17 Gitlinks (15 MIT, 2 isolated Apache-2.0). The [machine-readable crosswalk](evidence/capability-coverage.json) counts each reference once by primary upstream domain. Cross-stage repositories such as GameFactory contribute across domains but are not double-counted. Counts are not quality scores, compatibility claims, or runtime acceptance. Optional/unadmitted referrals are not counted.

Evidence comes from the registry, [qualification](QUALIFICATION.md), [engine starters](ENGINE_STARTERS.md), [native engine qualification](NATIVE_ENGINE_QUALIFICATION.md), and [admission register](COMPONENT_ADMISSION.md). Existing smoke evidence is historical and bounded; no new upstream runtime executed during this audit. P0 = critical evidence for North Star; P1 = meaningful production gap; P2 = conditional/specialist follow-up. Priorities are recommendations, not feature authorization.

| Primary domain | References | Representative upstream | Existing evidence | Remaining gap |
|---|---:|---|---|---|
| Workflow and agent skills | 81 | GameFactory-3A, Skillz, Resource2Skill | Bounded existing routing and configuration; skills are references, not executed automatically. | P0: reproducible multi-stage run and provenance trace; keep routing unchanged. |
| 2D art and layout | 30 | Sprite Forge, Pixelorama, LDtk, GodSVG | Existing Godot image handoff and Pixelorama import/export smoke. | P1: original generated art consistency, HD-2D composition and map collision/tileset interoperability. |
| 3D geometry, CAD and asset preparation | 41 | Sculta, TRELLIS.2, glTF Transform, Blender | Existing Sculta script GLB output and Godot GLB handoff. | P1: Optic Rift license publication; model/asset rights, retopology, UV and full PBR baking. Blender separately installed; no bundled GPL. |
| Engine control | 15 | Godot, Unity, Unreal, Bevy, Phaser, Three.js | Four of six targets have bounded headless smoke; Godot MCP and Bevy ECS reference verified. | P0: installed Unity/Unreal acceptance, bounded web MCP containment; engine-specific integration needed. |
| Animation and cinematics | 18 | Ozz, GameFXAI, UniVRM, Phantom Camera, Three-VRM, Rhubarb | Source references only for these animation tools. | P1: coherent rig/retarget/face/voice handoff; visual animation quality and timing; no clips or models admitted. |
| Narrative and quests | 10 | Ink, Yarn Spinner, Tracery, Quest Manager | Original narrative validation exists; upstream runtimes unqualified. | P1: branching state, quest progression and replayable authored dialogue acceptance. |
| Gameplay systems and economy | 18 | Godot Gameplay Systems, Inventory System, SaveKit, Mesa | Source coverage, not validated game rules. | P1: project-specific balance, persistence/security, ability and inventory consistency. |
| NPC intelligence and navigation | 13 | llama.cpp, Beehave, LimboAI, Recast JS, RVO2 | Source or wrapper coverage; no NPC/crowd runtime acceptance. | P1: local inference rights/dependencies, safety and navigation; native Recast external (Zlib). |
| World and terrain | 16 | FastNoiseLite, DeBroglie, Terrain3D, Voxel Tools | Source coverage for generation and region editing. | P1: reproducible seed, large-world streaming and gameplay traversal. |
| Physics, destruction and VFX | 17 | Jolt, Blast, GameFactory via workflow, fluid scopes | Bounded source, no combined physics/VFX runtime acceptance. | P2: shader attribution and portability; fluid follow-up explicitly deferred, no further pursuit this round. |
| Rendering, material and textures | 15 | MaterialX, Filament, Basis, DirectXTex, weather system | Selected IBL/fog wiring, texture and material source. | P1: full UV/PBR baking, volumetrics and shader provenance; Blender external workflow, PolyBake held. |
| Audio, speech and SFX | 21 | Sonic Rift, Kokoro, Chatterbox, Resonance Audio, jfxr, Tone.js | Existing bounded external Kokoro CPU and Godot WAV handoff; newly admitted synthesis primitives unexecuted. | P1: permitted voices/models, original SFX output fidelity and spatial mixing; no media/model bundling. |
| UI, accessibility and localization | 6 | Yoga, AccessKit, Fluent, Radix | Source-only UI/accessibility/localization references. | P1: human keyboard/controller, screen-reader and translated text acceptance. |
| Networking and modding | 15 | Colyseus, ENet, MonoMod, Harmony/HarmonyX | Source references, no network service or patching enabled. | P2: authority, latency, mod isolation and untrusted content security. |
| QA, replay and measurement | 18 | GUT, gdUnit4, glTF Validator, Tracy, Benchmark, OpenTelemetry | Existing starter smoke/asset validation; not full QA, QA tools source-only. | P0: gameplay replay and assertions, human playtest, performance baselines and cross-stage failure recovery. |
| Delivery and provenance | 5 | butler, C2PA | Source-only delivery and metadata scopes. | P0: reproducible package, release-platform checks/signing and artifact provenance; no publishing or telemetry enabled. |


## Decisions and remaining blockers

- All 16 primary domains have source references; none is thereby certified complete. No claim that an end-to-end autonomous generator exists or is required. The North Star is the comprehensive toolkit and skill set for human-directed AI game creation.
- **Admitted:** eight additional MIT scopes (82 files) for Harmony/HarmonyX, UniVRM, Phantom Camera and Tone.js. Exact CRLF license notices preserved; Godot historical camera source and file-header grant independently checked. See the admission register and research matrix for precise boundaries.
- **Optic Rift:** owner-controlled Apache-2.0 publication still pending; LICENSE lookup on main returned 404. Retain the existing 49-file candidate only; review effective licensed revision after publication. No admission until then.
- **Upstream clarification:** [Sculta #1001](https://github.com/wrong-nebula/sculta/issues/1001), [Vecto3d #43](https://github.com/lakshaybhushan/vecto3d/issues/43), [GameFactory #121](https://github.com/OpenDCAI/GameFactory-3A/issues/121) open, no comments at check. Prior 14-day window remains: January 6 checkpoint, January 13 decision, January 29 follow-up. Silence is not permission. No upstream message sent in this audit.
- **Stronger alternatives:** Phantom Camera core adds actual camera/host orchestration beyond resource definitions; Tone oscillator/envelope source broadens original SFX building blocks beyond parameter-only jfxr; UniVRM control rig complements existing retargeting and expression sources. Full PBR bake remains a meaningful deficiency: prefer the separately acquired [Blender baking workflow](https://docs.blender.org/manual/en/latest/render/cycles/baking.html), with PolyBake held as a candidate, rather than imply IBL baking is PBR-map baking. Recast native and other out-of-allowlist sources are external referrals, not bundled. See [external referrals](EXTERNAL_REFERRALS.md).
- **Do not add more overlapping repositories solely to increase counts.** Focus next on the still-blocked precise source boundaries and the evidence deficits above. No model weights, artwork, audio, proprietary code, new runtime, pipeline feature, editor activation, or public upstream communication is authorized by this audit.

## Completion criteria for future qualification (not authorized execution)

1. Confirm the selected original game brief, legal asset/model provenance, tool versions, and repeatable stages with a clean checkout.
2. Validate reproducible art, geometry, audio and narrative handoffs with expected outcomes and failure cases; record the engine and asset provenance.
3. Verify engine scene, gameplay/input, state/persistence, accessibility, visual/audio quality and performance on the appropriate targets; require actual editor evidence for Unity/Unreal.
4. Preserve test results and package provenance; verify a playable original game through a human-directed workflow, with no implied autonomy or platform publication.

Feature expansion stays paused. Source admission and explicit external referrals are distinct from runtime authorization.
