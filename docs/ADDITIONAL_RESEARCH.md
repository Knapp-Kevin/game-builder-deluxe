# Additional discovery and qualification queue

Snapshot: 2026-12-29. Candidate selection draws on existing technical catalog research and public Skillz review records. Only public repository evidence is included here. Each root LICENSE was retrieved at the exact listed commit. Stars and latest commit date were obtained from GitHub APIs. A root license is **not** clearance of dependencies, assets, binaries, models or runtime authority.

| Candidate / exact source | Stars | Commit date | Root license / blob | Capability | Disposition | Prerequisites |
|---|---:|---|---|---|---|---|
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta/tree/36d0cfe89252ebdfd3bd8918f3783af2e897d275) | 41,879 | 2026-12-29 | [MIT](https://github.com/wrong-nebula/sculta/blob/36d0cfe89252ebdfd3bd8918f3783af2e897d275/LICENSE) (`6a5203323e33`) | Procedural 3D geometry, CLI/MCP, GLB | External-only: native CLI/MCP and Godot handoff passed; bundled rights not cleared | Rust 1.82+ or Node; no GPU required by upstream |
| [Orama-Interactive/Pixelorama](https://github.com/Orama-Interactive/Pixelorama/tree/f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa) | 11,631 | 2026-12-29 | [MIT](https://github.com/Orama-Interactive/Pixelorama/blob/f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa/LICENSE) (`4baf05ee8fc0`) | 2D pixel art, animation, tilemaps | External-only: pixel-perfect export and Godot import passed | Godot-based desktop app |
| [MewPurPur/GodSVG](https://github.com/MewPurPur/GodSVG/tree/53bda45eceead3cd810c869e7f1df030441173cc) | 2,838 | 2026-12-28 | [MIT](https://github.com/MewPurPur/GodSVG/blob/53bda45eceead3cd810c869e7f1df030441173cc/LICENSE) (`f8ed7fc7b256`) | Vector UI art | P2 external editor; export fixtures | Godot-based app |
| [lakshaybhushan/vecto3d](https://github.com/lakshaybhushan/vecto3d/tree/d8078ffb7df9e03c32bad0c58f6dad743b0bafd7) | 1,500 | 2026-12-10 | [MIT](https://github.com/lakshaybhushan/vecto3d/blob/d8078ffb7df9e03c32bad0c58f6dad743b0bafd7/LICENSE) (`affc2919584a`) | SVG extrusion to GLB | P2 external adapter; verify output and asset/dependency rights | Node/Three.js |
| [hexgrad/kokoro](https://github.com/hexgrad/kokoro/tree/dfb907a02bba8152ca444717ca5d78747ccb4bec) | 11,219 | 2025-08-06 | [Apache-2.0](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/LICENSE) (`261eeb9e9f8b`) | Local lightweight TTS | External-only: CPU speech and Godot import passed; model/voice and transitive rights not fully cleared | Python/ONNX or upstream runtime |
| [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox/tree/cc812d31d4a9b05452a1b906b086f5417a4cbd4a) | 29,380 | 2026-12-26 | [MIT](https://github.com/resemble-ai/chatterbox/blob/cc812d31d4a9b05452a1b906b086f5417a4cbd4a/LICENSE) (`c1e82fe06523`) | Expressive TTS / NPC voices | P2 isolated process; consent and checkpoint provenance before voice generation | Python/PyTorch; accelerator optional per variant |
| [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2/tree/75fbf0183001ed9876c8dbb35de6b68552ee08bd) | 14,197 | 2026-06-05 | [MIT](https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/LICENSE) (`79656060de00`) | Image-to-3D with PBR | P2 isolated evaluation; 24 GB VRAM upstream recommendation exceeds 16 GB target GPU | Linux/NVIDIA CUDA; model and renderer dependencies |
| [nuskey8/UnityAgentClient](https://github.com/nuskey8/UnityAgentClient/tree/e1ae59b57256c40958811a6e03e6c5cd6bac0f07) | 287 | 2025-11-05 | [MIT](https://github.com/nuskey8/UnityAgentClient/blob/e1ae59b57256c40958811a6e03e6c5cd6bac0f07/LICENSE) (`c4f05a849052`) | Unity ACP and MCP alternative | External-only held; vendored DLLs and unauthenticated console endpoint; see engine qualification | Unity 2021.3+ and Node |
| [j4flmao/agent-skills](https://github.com/j4flmao/agent-skills/tree/bee4cfce58544ee4cb602cd12a4be61ee8956886) | 56 | 2026-11-17 | [MIT](https://github.com/j4flmao/agent-skills/blob/bee4cfce58544ee4cb602cd12a4be61ee8956886/LICENSE) (`0e8b6e6d8678`) | Game architecture and web 3D reference skills | Reference only; use historically reviewed pin below, not latest unchanged | Agent skill host |
| [vl4dt/godot-skills](https://github.com/vl4dt/godot-skills/tree/5632f73596f8f0f7dc120ddb0b98556cbf3eaeb8) | 58 | 2026-12-25 | [MIT](https://github.com/vl4dt/godot-skills/blob/5632f73596f8f0f7dc120ddb0b98556cbf3eaeb8/LICENSE) (`241aa3f1e7c5`) | Godot-specific agent workflows | Reference only: 17/23 packages rejected unchanged in existing Skillz review | Agent skill host |
| [microsoft/Resource2Skill](https://github.com/microsoft/Resource2Skill/tree/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866) | 672 | 2026-12-02 | [MIT](https://github.com/microsoft/Resource2Skill/blob/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866/LICENSE) (`22aed37e650b`) | Tool-procedure skill distillation | P3 Blender domain: 11-file MIT inert source lock; full corpus and execution held | Python/LLM and target DCC environments |

## Sculta: first priority for local procedural 3D

At the inspected revision, Sculta is a standalone Rust modeling system with a modeling language, CLI, MCP server, geometry checks, rendering and GLB export. It is complementary to Blender: use Sculta first for parametric props, modular structures and simple hard-surface objects; use Blender for organic modeling, rigging, animation, scene layout and final cleanup. It is not a replacement for all Blender functions.

The current root LICENSE and vendored fastlibjpeg LICENSE are MIT; source scan found a GPL reference in a research catalog, not source-code license declarations. However the checkout includes prebuilt `wasm/sculta.wasm`, reference meshes, and a research corpus. Native locked build and three props now pass; see [external adapter evidence](EXTERNAL_ADAPTERS.md). Binary/asset provenance remains unresolved, and the locked unicode-ident dependency has an additional Unicode-3.0 license outside the strict allowlist. Do not add a Gitlink. Earlier third-party metadata conflicts on the project license; use its exact LICENSE rather than the aggregator.

## Skillz: selective methods, not blanket installations

Use the exact reviewed method source, not an entire unqualified collection. The public [Skillz index](https://github.com/Knapp-Kevin/skillz/blob/994c1d3ca0a1d207b29026a148b175ae70f14434/INDEX.md) records review status.

| Method | Existing evidence | Route |
|---|---|---|
| [OpenAI Game Studio](https://github.com/Knapp-Kevin/skillz/blob/994c1d3ca0a1d207b29026a148b175ae70f14434/docs/reviews/2026-11-01-openai-game-studio-nine-candidate-vetting.md) | 7 reference-only / 2 rejected; MIT manifest but no controlling LICENSE at inspected pin | Host-provided game studio, sprite alignment, Phaser, Three.js, R3F and playtest methods; no vendoring |
| [j4flmao game/Web3D review](https://github.com/Knapp-Kevin/skillz/blob/994c1d3ca0a1d207b29026a148b175ae70f14434/docs/reviews/2026-11-01-j4flmao-game-web3d-eight-candidate-vetting.md) | MIT LICENSE checked at `982203e52afe0b726a7847599a8bfb293890e0c5`; 7 reference-only / 1 reject | ECS, Godot, netcode, web3D; independently validate version-specific advice |
| [Godot skills review](https://github.com/Knapp-Kevin/skillz/blob/994c1d3ca0a1d207b29026a148b175ae70f14434/docs/reviews/2026-11-03-q2-five-new-source-families-static.md) | MIT LICENSE checked at `1ae280d35f2cc3931d4d8eb63f4bac82d6acf4a0`; 6 reference-only / 17 rejected unchanged | Use selected methods only; reject incompatible Godot 3/invented API examples |
| [Blender assembly and Ink playtest](https://github.com/Knapp-Kevin/skillz/blob/994c1d3ca0a1d207b29026a148b175ae70f14434/docs/reviews/2026-11-05-issue402-jobsearch-blender-ink-three.md) | MIT root LICENSE verified in dcc-mcp/dcc-mcp-blender at `8d8027fe4377b4d399d545869fc11b80e04ff785` and bladecoder/narrative-skills at `c0948f7970178b72bb9561030372e75d303d37b3` | Reference-only scene assembly and interactive narrative tests; do not execute destructive scripts |
| [Sound design review](https://github.com/Knapp-Kevin/skillz/blob/994c1d3ca0a1d207b29026a148b175ae70f14434/docs/reviews/2026-11-03-q10-audio-sound-design-sixteen-file-static.md) | MIT root LICENSE verified in salomonMuriel/media-production-skills at `6ba42845c9d355776fb10091e47ee32e035509fc`; unguarded deletion | Adapt method only: timing, loudness, peaks and blind comparisons |
| Narrative systems: systemic-worldbuilding, interactive-fiction, table-tone, world-fates | Three method blobs matched at jwynia/agent-skills e02ec7e226a6e4f8419fd3b88a1d8e472d421b32; no exact LICENSE found. World-fates December 24 review rejected unchanged (untrusted download/execution). | Reference only for the first three; world-fates rejected unchanged. Original narrative validator, no copied skill files. |

## Next admission order

1. Sculta: bounded native and GLB handoff passed; keep external.
2. Pixelorama: bounded CLI export passed; keep external.
3. Kokoro: bounded CPU speech passed; keep external and require intended-use rights review.
4. Unity Agent Client: static audit completed; editor connection and endpoint security remain pending. See [engine qualification](ENGINE_QUALIFICATION.md).
5. Vecto3d/GodSVG: deterministic art asset utilities; compare to Sculta and existing editors.
6. TRELLIS.2 and Chatterbox: defer heavy model runtime qualification until resource and model-rights checks are approved.

Repeat discovery periodically, but don't automatically install or promote newly discovered tools. Record exact pins, license text and sidecars, successful representative handoffs, failure/rollback behavior and a measured benefit over existing routes.

## Admission-only follow-up

The historical Godot Skills and Narrative Skills pins are now inert reference Gitlinks. Other candidates are recorded with explicit external-only dispositions in the [component admission register](COMPONENT_ADMISSION.md) and manifest. Earlier method rejection decisions remain binding; no automatic upstream execution. New feature expansion is paused.
