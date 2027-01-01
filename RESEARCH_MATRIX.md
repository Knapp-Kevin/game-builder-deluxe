# Research matrix

Snapshot: 2026-12-29 (UTC). Star counts and most-recent-commit dates are observations, not guarantees. Included sources have an exact upstream `LICENSE` verified at the pinned Git commit. Transitive dependencies, vendored assets and runtime licenses still require independent audits.

| Repository | Stars | Last commit | License verified | Capability | Integration | Runtime prerequisites |
|---|---:|---|---|---|---|---|
| [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge/tree/b04eff2879d7197150dc0cc62ced638d3f0ddeb8) | 12939 | 2026-12-29 | MIT (pinned LICENSE) | 2D sprites/maps | Gitlink `external/agent-sprite-forge` | Python; optional image provider |
| [diivi/aseprite-mcp](https://github.com/diivi/aseprite-mcp/tree/a7cda6ae73e288007df83e0b100248b26dc57d3f) | 1319 | 2026-12-21 | MIT (pinned LICENSE) | 2D pixel editing | Gitlink `external/aseprite-mcp` | Aseprite; Python/uv |
| [Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp/tree/1209744fad78f3998f98c7394fd0f6ef50da5281) | 7438 | 2026-04-16 | MIT (pinned LICENSE) | Godot 4 engine MCP | Gitlink `external/godot-mcp` | Node/npm; Godot 4 |
| [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp/tree/e40654f80611bf838de431cfe450e172096bdb3b) | 17183 | 2026-12-29 | MIT root; Unity Companion / Package Distribution nested license | Unity engine MCP | EXTERNAL ONLY; rejected Gitlink | Unity Editor; upstream server setup |
| [scenario-labs/skills](https://github.com/scenario-labs/skills/tree/97d5988ceb54d6d29fce919bb1e3b199cd93c7f8) | 6203 | 2026-12-29 | MIT (pinned LICENSE) | Game agent skills | Gitlink `external/scenario-skills` | Agent skill host; BYOK for hosted features |
| [arjun988/blender-skills](https://github.com/arjun988/blender-skills/tree/7867ac6d76b274f6b7fce65d53d996e4aed3ef2c) | 10256 | 2026-12-29 | MIT (pinned LICENSE) | 3D Blender skills | Gitlink `external/blender-skills` | Blender external binary |
| [dhakalnirajan/blender-open-mcp](https://github.com/dhakalnirajan/blender-open-mcp/tree/30338db3b69d73dfdffb4768771e8356d3160360) | 128 | 2026-10-27 | MIT (pinned LICENSE) | 3D Blender MCP | Gitlink `external/blender-open-mcp` | Blender and MCP service |
| [Blackjack200/mcp-bevy-buddy](https://github.com/Blackjack200/mcp-bevy-buddy/tree/3d15fab741fad184b321070e0f2cab5110e0910f) | 8 | 2025-11-07 | MIT (pinned LICENSE) | Bevy source/examples MCP | Gitlink `external/bevy-buddy` | Node, Rust, Cargo |
| [DmitriyGolub/threejs-devtools-mcp](https://github.com/DmitriyGolub/threejs-devtools-mcp/tree/8151443ce29226096edac93d251ceff481111de0) | 162 | 2026-10-14 | MIT (pinned LICENSE) | Three.js scene MCP | Gitlink `external/threejs-devtools-mcp` | Node/npm and Three.js project |
| [koshimazaki/UE-AUDIO-MCP](https://github.com/koshimazaki/UE-AUDIO-MCP/tree/898aca64be83f7aa2183c5ca863c5be52c43baed) | 8 | 2026-09-26 | MIT root; GPL ReSID vendor source | Unreal audio MCP | EXTERNAL ONLY; rejected Gitlink | Unreal Editor; optionally Wwise |
| [Ludo-AI/ludo-cli](https://github.com/Ludo-AI/ludo-cli/tree/1746cf5f53dc32cdd4a7dd27fa43e617135bbe83) | 21 | 2026-12-29 | MIT root; CC0 sample assets, unclear WebP fixture rights | Asset/audio/BYOK CLI | External-only, excluded from bundling | Node/npm; optional hosted account |
| [SubmitGame/awesome-ai-game-dev-tools](https://github.com/SubmitGame/awesome-ai-game-dev-tools) | 109 | 2026-12-29 | CC0-1.0 | Discovery/review | Discovery reference; excluded by strict allowlist | Independent setup |
| [Yuan-ManX/ai-game-devtools](https://github.com/Yuan-ManX/ai-game-devtools) | 1458 | 2026-12-24 | MIT | Discovery/review | Research list only; no new executable integration | Independent setup |
| [simoninithomas/awesome-ai-tools-for-game-dev](https://github.com/simoninithomas/awesome-ai-tools-for-game-dev) | 1085 | 2024-11-19 | CC0-1.0 | Discovery/review | Discovery reference; excluded by strict allowlist | Independent setup |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 19256 | 2026-12-27 | Apache-2.0 | Discovery/review | Optional separately installed router; not bundled | Independent setup |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | 42430 | 2026-12-29 | GPL-3.0 | Discovery/review | External user-installed process only; not bundled | Independent setup |
| [nodetool-ai/nodetool](https://github.com/nodetool-ai/nodetool) | 754 | 2026-12-29 | AGPL-3.0 metadata; LICENSE file unavailable | Discovery/review | Rejected, license file not verified | Independent setup |
| [nodetool-ai/fast-blender-mcp](https://github.com/nodetool-ai/fast-blender-mcp) | 0 | 2026-12-27 | GPL-2.0 | Discovery/review | Rejected from bundling | Independent setup |
| [0x0funky/agent-game-forge](https://github.com/0x0funky/agent-game-forge) | 245 | 2026-05-20 | Apache-2.0 | Discovery/review | Separate IDE; optional reference, not bundled | Independent setup |

MIT at root does not relicense third-party binaries, model outputs, game engines, SaaS APIs, assets or transitive packages. GPL software stays out-of-tree; Apache-2.0 routing skills stay separately installed and retain their notices.

## Follow-up discovery

See [additional candidate assessment](docs/ADDITIONAL_RESEARCH.md) for license and capability review of Sculta, Skillz and the resource catalog.

## Engine qualification update

- [Bevy v0.18.1](https://github.com/bevyengine/bevy/tree/f667c282dad2c1419afb5836ded22a3ec263970e): exact MIT/Apache dual license files inspected; external reference only, no source or assets bundled. Original read-only adapter passed.
- Bevy Buddy and Three.js DevTools: pinned source references retained; raw MCP runtime configuration held pending security remediation.
- [Unity Agent Client](https://github.com/nuskey8/UnityAgentClient/tree/e1ae59b57256c40958811a6e03e6c5cd6bac0f07): exact MIT root; binary provenance, editor and security gates held.

See [engine qualification evidence](docs/ENGINE_QUALIFICATION.md).

## Expanded engine candidate review

| Repository / version | Pin / date | License disposition | Runtime route |
|---|---|---|---|
| [Epic Unreal skills](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) | `0e27bde2b55c` / 2026-10-23 | Exact MIT LICENSE verified; pinned Gitlink, reference only | Supported external Unreal Editor + official MCP |
| [DCC Buddy Unreal](https://github.com/dcc-mcp/dcc-mcp-unreal) | `313058415cd8` / 2026-12-28 | Root and packaging MIT verified; external-only, media/deps/native code review pending | Unreal Editor + Python |
| [DCC Buddy Unity](https://github.com/dcc-mcp/dcc-mcp-unity) | `e089a6b1b6ba` / 2026-12-26 | Root and nested UPM MIT verified; external-only, media/deps/bridge review pending | Unity Editor + Python |
| [NightVibes33/UnrealMCP](https://github.com/NightVibes33/UnrealMCP) | `d6380f66740a` / 2026-12-28 | No controlling LICENSE; rejected | None |
| [Phaser](https://github.com/phaserjs/phaser) | npm 3.90.0 | Exact MIT package LICENSE, external npm lock | Local browser 2D |
| [Three.js](https://github.com/mrdoob/three.js) | npm 0.180.0 | Exact MIT package LICENSE, external npm lock | Local browser WebGL |

Star counts were not obtained for these newly audited candidate pins; no inferred values. See [engine evidence](docs/ENGINE_STARTERS.md).

## Shared-core security follow-up

| Candidate | Stars observed 2026-12-29 ET | Exact evaluated pin / timestamp | License | Layer / integration | Runtime prerequisites |
|---|---:|---|---|---|---|
| [dcc-mcp/dcc-mcp-core](https://github.com/dcc-mcp/dcc-mcp-core) | 86 | 696e96494ecb779b6052f0dd4bf5e90dd6bf324b / 2026-11-28 | Exact MIT root inspected; release inventory not cleared | Shared DCC bridge; external-only, held after negative peer-authentication test | Python, websockets, separately reviewed native server and editor |

See [qualification evidence](docs/DCC_BUDDY_QUALIFICATION.md).

## Component admission follow-up

See [component admission register](docs/COMPONENT_ADMISSION.md) for exact historical pins, root license hashes, additional asset/license findings and incorporation decisions. Godot Skills and Narrative Skills were admitted as source-only MIT Gitlinks; the remaining inspected sources have explicit external-only dispositions. Earlier rows preserve historical observations, not current admission status.

Final admission follow-up: historical game/Web3D reference Gitlink (MIT) and separately isolated Agent Game Forge reference Gitlink (Apache-2.0) are incorporated, with exact notices and unchanged runtime gates. See [current dispositions](docs/COMPONENT_ADMISSION.md).

## Focused license resolution

| Repository / version | Exact pin / date | Verified license | Disposition |
|---|---|---|---|
| [DCC Buddy Blender v0.1.25](https://github.com/dcc-mcp/dcc-mcp-blender/tree/11c2e462f31ad8b4a9ec5aaaba5e3aa05f4e5ef9) | 11c2e462f31ad8b4a9ec5aaaba5e3aa05f4e5ef9 / 2026-07-12 | MIT exact LICENSE | Inert Gitlink `external/dcc-mcp-blender`; runtime and newer pin held |
| [DCC Buddy Core v0.10.0](https://github.com/dcc-mcp/dcc-mcp-core/tree/adabad4fb64d983d52b4f148147497351354633d) | adabad4fb64d983d52b4f148147497351354633d / 2026-03-28 | MIT exact LICENSE | Inert Gitlink `external/dcc-mcp-core`; not a compatible runtime dependency of Blender v0.1.25 |
| [Pixelorama's standalone GIF addon upstream](https://github.com/jegor377/godot-gdgifexporter/tree/76bd1f8b3f47ffe977a20673c13a0e16de7c5e61) | 76bd1f8b3f47ffe977a20673c13a0e16de7c5e61 / 2025-11-06 | MIT root and two nested licenses; sample media unverified | Source-boundary investigation only; external-only, no Gitlink or new feature |

The prior star observations are retained; no new star count was obtained for these historic tags or the GIF addon. See [focused evidence](docs/COMPONENT_ADMISSION.md#focused-licensing-blocker-resolution-2026-12-29) for Sculta, Pixelorama and DCC Buddy Unity/Unreal exclusions and runtime prerequisites.

## Scoped package follow-up (2026-12-30)

| Component | Verified source boundary | License | Disposition |
|---|---|---|---|
| [DCC Buddy Unity 0.19.0](https://pypi.org/project/dcc-mcp-unity/0.19.0/) | Wheel exact SHA-256 and 98 source files at e089a6b1b6ba264554625bfbad1add78c845e5e8 | MIT root and embedded Unity package | Inert pinned wheel reference; no install or runtime binding |
| [Sculta API 0.6.0](https://github.com/wrong-nebula/sculta/tree/36d0cfe89252ebdfd3bd8918f3783af2e897d275/python) | Exact python/ Git tree | MIT root and package declaration | Inert VCS subdirectory pin; CLI remains external |
| [Pixelorama GIF exporter](https://github.com/Orama-Interactive/Pixelorama/tree/f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa/addons/gdgifexporter) | Exact addon Git tree | MIT root and two nested licenses | Inert scoped reference; whole editor remains external |
| [DCC Buddy Unreal 0.3.19](https://pypi.org/project/dcc-mcp-unreal/0.3.19/) | Exact wheel hash, no included LICENSE, plugin icon retained | Metadata MIT only; exact release license absent | Held; newer source package also has unresolved derivative notice |

See [scoped admission evidence](docs/COMPONENT_ADMISSION.md#scoped-package-admission-2026-12-30). No new discovery scope, dependencies installed, or features enabled.

## Native Unreal and release wheel follow-up (2026-12-30)

| Component | Exact scope | License | Admission |
|---|---|---|---|
| [DCC Buddy Unreal native source](https://github.com/dcc-mcp/dcc-mcp-unreal/tree/313058415cd82a65e6dc459b306e7efcf1fe99ae/unreal/plugin/Source) | 12 source files, 313058415cd82a65e6dc459b306e7efcf1fe99ae | MIT root and Fab license, author NOTICE | Inert source subtree; whole plugin, wheel and attributed Python skill held |
| [DCC Buddy Blender 0.2.35](https://pypi.org/project/dcc-mcp-blender/0.2.35/) | Published wheel and source f4321fd9d0174adcbc05eaf6822b606e6a70d5af, 2026-12-26 | Exact MIT root/license member | Inert wheel lock; Core and editor not approved |
| [Coplay Unity server 10.4.0](https://pypi.org/project/mcpforunityserver/10.4.0/) | Published wheel and source a2918e7255010d5dfa7ce0dfc149f4411635f228 | Exact MIT root and Server/license | Inert wheel lock; Unity editor package excluded |
| [DCC Buddy Core 0.22.7](https://pypi.org/project/dcc-mcp-core/0.22.7/) | Pure Python wheel | MIT root; generated 710-package inventory not cleared | Held |

[Evidence and applicable limits](docs/COMPONENT_ADMISSION.md#native-unreal-and-release-wheel-follow-up-2026-12-30). New source package locks are dependency references, not Gitlinks or installed runtimes; no engine/control features added.

## Core, Unreal skill and Sculta scoped follow-up (2026-12-30)

| Source | Exact pin | License / integration |
|---|---|---|
| [DCC Buddy Core Python source](https://github.com/dcc-mcp/dcc-mcp-core/tree/5e4466b6043b48a3f61ebb24681da6574445ec80/python/dcc_mcp_core) | 5e4466b6043b48a3f61ebb24681da6574445ec80 | MIT exact LICENSE and NOTICE; inert subtree, full release/runtime held |
| [DCC Buddy Unreal domain skills](https://github.com/dcc-mcp/dcc-mcp-unreal/tree/313058415cd82a65e6dc459b306e7efcf1fe99ae/src/dcc_mcp_unreal/skills) | 313058415cd82a65e6dc459b306e7efcf1fe99ae | MIT root/NOTICE and explicit skill metadata; actors/assets/level/PIE/playtest-agent source locks only |
| [Sculta Rust source boundaries](https://github.com/wrong-nebula/sculta/tree/36d0cfe89252ebdfd3bd8918f3783af2e897d275/crates) | 36d0cfe89252ebdfd3bd8918f3783af2e897d275 | Exact MIT root; CLI/MCP/lang crates and core src/ locked inert; runtime and whole repository external |
| [Ludo CLI](https://github.com/Ludo-AI/ludo-cli/tree/1746cf5f53dc32cdd4a7dd27fa43e617135bbe83/src) | 1746cf5f53dc32cdd4a7dd27fa43e617135bbe83 | MIT root, CC0-derived minimp3 and separately attributed codecs; whole source subtree held |

[Detailed evidence](docs/COMPONENT_ADMISSION.md#core-unreal-skill-and-sculta-source-boundary-follow-up-2026-12-30). Scoped source lock entries do not grant runtime or installation authority.

## Remaining source boundary follow-up (2026-12-30)

- [Gamedev agent skills v1.0.0](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/68622882bc0f969b304558928321a5f8c09c86a3): 2026-06-25; exact Apache-2.0 LICENSE and NOTICE; isolated source Gitlink only, no router activation. Newer media-bearing tree remains external.
- Unity Agent Client, GodSVG, Vecto3d and O-Voxel (two scopes): exact MIT source-only references in the package lock, no full repository, engine deployment or asset bundling.
- Chatterbox historical tag, Media Production Skills historical source and Kokoro remain held for their respective prior licensing/asset boundaries.

See [exact pins and scope evidence](docs/COMPONENT_ADMISSION.md#isolated-router-and-remaining-clean-source-boundaries-2026-12-30); existing star/date observations retained.

## Chatterbox, Kokoro and TRELLIS.2 attribution follow-up (2026-12-30)

| Candidate | Scope and disposition |
|---|---|
| Chatterbox | Three exact MIT source scopes (12 files) locked; mixed-origin full package and voice/model materials remain held. |
| TRELLIS.2 | Exact MIT model subtree (93 files) locked following audit of referenced GLIDE MIT source at 69b530740eb6cef69442d6180579ef5ba9ef063e (2022-03-21). Existing O-Voxel scopes unchanged. |
| Kokoro | Two isolated Apache-2.0 source scopes (11 files), Python and JavaScript; StyleTTS2 root MIT at 5cedc71c333f8d8b8551ca59378bdcc7af4c9529 (2024-03-06), four exact cited files verified. Published wheel differs from inspected pin; no runtime, voices or models admitted. |

See [source attribution evidence](docs/COMPONENT_ADMISSION.md#chatterbox-kokoro-and-trellis2-source-attribution-follow-up-2026-12-30), exact license notices and both source locks. GLIDE and StyleTTS2 are attribution evidence only, not new component admissions. Existing star/date observations retained.

## GameFactory-3A qualification (2026-12-30)

| Repository | Stars / last commit | Verified license and capability | Integration / prerequisites |
|---|---|---|---|
| [OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5) | 2,040 / 2026-12-29 | Exact Apache-2.0 root; mixed third-party content (Tencent community license, CPython port and MIT TRELLIS/GLIDE). Agent skills, assets, engine controls, code generation and QA. | 50 isolated scoped source references (769 files). No full Gitlink or runtime. Python, engine SDKs, Node, GPU model runtimes, BYOK API credentials and asset rights are separate gates if later authorized. |

See [admission and exclusions](docs/COMPONENT_ADMISSION.md#gamefactory-3a-isolated-admission-2026-12-30). Existing model and adapter scope freeze preserved.

## GameFactory-3A VFX and utility follow-up (2026-12-30)

Five additional inert Apache-2.0 selections (99 files) at the existing pin: Godot, Unreal and Unity VFX, geometry code, and motion utilities. img2threejs geometry provenance verified against the 2026-08-25 Apache-2.0 snapshot `1df8b89281bb2f2d940ee82bad64d48a870690da`; Puppeteer Apache-2.0 root verified but credited export_glb.py unresolved. See [admission and explicit exclusions](docs/COMPONENT_ADMISSION.md#gamefactory-3a-vfx-geometry-and-motion-follow-up-2026-12-30). These upstreams are attribution evidence, not new runtime components.

### GameFactory-3A shader provenance follow-up (2026-12-30)

[Inverse-VFX](https://huggingface.co/datasets/dongyu2005/Inverse-VFX/tree/89f1751925f2d8dc4a4f084b688a77f406ff4470) | immutable revision 89f1751925f2d8dc4a4f084b688a77f406ff4470 | MIT executor code, CC-BY-4.0 dataset/author assets and other separately licensed assets | VFX provenance only, no new runtime | Actual three executor MIT LICENSE files retrieved with identical SHA-256; one Unity lighting helper admitted at existing GameFactory pin. Fluid-master and Unreal post-processing source chains remain held; Seed3D/Puppeteer export_glb.py still unresolved. See [exact dispositions](docs/COMPONENT_ADMISSION.md#gamefactory-3a-shader-and-puppeteer-provenance-follow-up-2026-12-30).

**Maintainer follow-up (2026-12-30):** [GameFactory-3A #121](https://github.com/OpenDCAI/GameFactory-3A/issues/121) requests source/notice clarification for the remaining VFX shader blocks and Puppeteer retarget attribution. The official Puppeteer pin is confirmed in GameFactory's installer; both advertised PR heads were also inspected without finding `export_glb.py`. No newly qualified files, no gate change. See [admission register](docs/COMPONENT_ADMISSION.md#upstream-clarification-requested-2026-12-30).

### North Star-aligned source qualification (2026-12-30)

- Chatterbox voice encoder: [four-file MIT scope](https://github.com/resemble-ai/chatterbox/tree/cc812d31d4a9b05452a1b906b086f5417a4cbd4a/src/chatterbox/models/voice_encoder), with [Real-Time-Voice-Cloning exact historical MIT notice](https://github.com/CorentinJ/Real-Time-Voice-Cloning/blob/911679d0c27fb57cde8ef2b5967e9ed2dd543e10/LICENSE.md) and five source hashes; upstream attribution evidence only. Weights, voices, S3Gen and runtime held.
- TRELLIS.2 [five O-Voxel conversion examples](https://github.com/microsoft/TRELLIS.2/tree/75fbf0183001ed9876c8dbb35de6b68552ee08bd/o-voxel/examples): MIT source-only reference; external helmet asset, model, native dependencies and execution excluded.
- Ludo remains external-only; no new source admission. See [admission evidence](docs/COMPONENT_ADMISSION.md#north-star-aligned-scoped-source-qualification-2026-12-30).

### Existing engine-entrypoint and palette source follow-up (2026-12-30)

- GameFactory-3A: 27 root Python entrypoint/build/runtime sources from [engine_adapters at the existing pin](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5/engine_adapters), Apache-2.0 isolated source selection; existing held shaders excluded.
- Pixelorama: [15-file MIT palette source](https://github.com/Orama-Interactive/Pixelorama/tree/f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa/src/Palette) with [exact historical MIT color-conversion notice](https://github.com/bottosson/bottosson.github.io/blob/d69831edb90ffdcd08b7e64da3c5405acd48ad2c/misc/colorpicker/License.txt), only as derivative provenance. No editor/runtime or unrelated source admission. See [qualification evidence](docs/COMPONENT_ADMISSION.md#existing-engine-entrypoint-and-palette-source-qualification-2026-12-30).

### Existing asset-routing source follow-up (2026-12-30)

- GameFactory-3A: [operator dispatchers](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5/operators) (six Python files) and [3D object-model entrypoints](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5/models/gen_3d_object) (seven Python files). Exact Apache-2.0 root notice and pinned file selections; nested vendor/asset/dependency code excluded. Inert references to existing generation routes, no API use, execution or feature expansion. See the [admission evidence](docs/COMPONENT_ADMISSION.md#existing-object-scene-and-motion-routing-source-qualification-2026-12-30).

### Existing pixel-art and regression source follow-up (2026-12-30)

- Pixelorama: four additional [MIT cel/layer and utility/3D tool source scopes](https://github.com/Orama-Interactive/Pixelorama/tree/f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa/src) (48 files); exact root notice, source hashes and attribution screening. Whole-tree, drawing/selection and parser attribution holds remain.
- GameFactory-3A: [selected adapter and model regression source](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5/test) (12 Python files); Apache-2.0 isolated reference with full exclusion inventory. No test execution, dependencies, assets or upstream API calls. See [admission evidence](docs/COMPONENT_ADMISSION.md#existing-pixel-art-and-regression-source-qualification-2026-12-30).

### Existing animation, canvas and regression source follow-up (2026-12-30)

- Pixelorama: seven [MIT timeline and canvas-related UI source subtrees](https://github.com/Orama-Interactive/Pixelorama/tree/f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa/src/UI), 136 text files. Timeline scroll attribution verified against [Godot 3.5](https://github.com/godotengine/godot/blob/991bb6ac74ac8c09d7683041b50a8ced3a2defb1/scene/gui/scroll_container.cpp) and [Godot 4.5](https://github.com/godotengine/godot/blob/876b290332ec6f2e6d173d08162a02aa7e6ca46d/scene/gui/scroll_bar.h); exact MIT notices and hashes preserved.
- GameFactory-3A: four additional [scene/audio/web regression source files](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5/test), isolated Apache-2.0 source-only. Existing provenance holds unchanged. See [admission evidence](docs/COMPONENT_ADMISSION.md#existing-animation-canvas-and-regression-qualification-2026-12-30).

### Editor controls and external referral follow-up (2026-12-30)

- Pixelorama: four additional [MIT UI subtrees](https://github.com/Orama-Interactive/Pixelorama/tree/f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa/src/UI), 59 files; root MIT and exact historical Material Maker notices retained.
- Material Maker (derivative provenance only, not a new component): [0.99](https://github.com/RodZill4/material-maker/tree/7f3b8f0e6c63dc924ee6a2923574c01c0c3437d0) (2022-04-10) and [1.4a1](https://github.com/RodZill4/material-maker/tree/5dbd41da982dec4a165fc7da36a6977a3d917f42) (2024-11-02); exact MIT LICENSE.md, gradient/curve source matches and source digests. No runtime or star observation; provenance evidence only.
- GameFactory-3A: four additional asset-composition/catalogue/installer contract source references (Apache-2.0 isolated), no execution. Existing holds unchanged.
- [External referral guide](docs/EXTERNAL_REFERRALS.md) specifies the appropriate official routes for already evaluated tools when project requirements exceed the qualified routes, without weakening admission or runtime gates.

See [detailed evidence](docs/COMPONENT_ADMISSION.md#editor-control-provenance-and-external-referrals-2026-12-30).

### Rotation shader and existing asset workflow source qualification (2026-12-30)

- Pixelorama: 75 additional MIT files in image-effect dialogs, helpers and rotation shader subtrees. Exact [Godot OmniScale](https://github.com/deakcor/godot-omniscale/tree/5dfee6e89cd955dd01dccfe70c9979f9b55bb1bf) root MIT and Lior Halphon embedded MIT notice, and [cleanEdge](https://gist.github.com/torcado194/e2794f5a4b22049ac0a41f972d14c329/43671bc6eb921e013b19ea74effecc3368fbd58c) author's exact source-embedded MIT notice verified as derivative provenance only. CleanEdge revision dated 2026-12-26; no new standalone package or star observation.
- Vecto3d: five additional MIT scoped source trees (23 files) at the existing pin, controls, editing, previews, forms and hooks; whole distribution and assets held.
- Ludo CLI: exact MIT public skill and OpenAPI specification at existing pin, inert documentation only. Full mixed codec/asset package and runtime held; BYOK route subject to service and output rights.
- [External referral guide](docs/EXTERNAL_REFERRALS.md) and README reflect these source boundaries. See [detailed evidence](docs/COMPONENT_ADMISSION.md#rotation-shader-provenance-svg-to-3d-and-asset-guidance-2026-12-30).

### Historical CLI and audio/visual candidate follow-up (2026-12-30)

| Source | Verified revision | License / status | Scope / prerequisites |
|---|---|---|---|
| [Ludo CLI historical](https://github.com/Ludo-AI/ludo-cli/tree/fbe6961f592826e3e61685a24568fbdaf58ee3cb) | v0.1.10, 2026-10-16 | MIT exact LICENSE; Gitlink | 60 text/config files, no codec corpus; source-only, Node >=20, service account only independently approved |
| [CosyVoice derivative provenance](https://github.com/FunAudioLLM/CosyVoice/tree/b6c5f9dfd2253c591969c8b13d72a6586e18de72) | 2025-05-27 | Apache-2.0 exact LICENSE | Evidence for four Chatterbox flow/pitch files; not a new runtime or dependency |
| [SmartSlicer derivative provenance](https://github.com/Variable-Interactive/SmartSlicer/tree/fd2b423497a377937dbc988e309cc95afd1436ca) | exact cited pin | MIT exact LICENSE for preview | Corrected notice only; region unpacker attribution remains held |
| [Sonic Rift](https://github.com/Knapp-Kevin/sonic-rift/tree/ead6098998040a64cf5bc070bda2a2725eb954f8) | exact main pin | Apache-2.0 / NOTICE; three isolated source scopes | Windows-first alpha, soundscape, provider adapters and local speech API; separate model/dependency/consent/security gates |
| [Optic Rift](https://github.com/Knapp-Kevin/optic-rift/tree/23ac7e4553ddc49a8d813c4af155238f036a0de3) | exact main pin | no controlling license; hold | Local-first image/video studio and model discovery; no validated video generation; evaluation-only |

No new star observations obtained. Pixelorama preferences and top-menu source scopes added under exact root MIT; Chatterbox source-only flow/pitch selection isolated. README and external referrals synchronized. See [admission evidence](docs/COMPONENT_ADMISSION.md#historical-cli-speech-and-rift-qualification-2026-12-30).

## S3Gen and Optic Rift follow-up (2026-12-30)

| Candidate | Exact revision | Disposition |
|---|---|---|
| [Chatterbox](https://github.com/resemble-ai/chatterbox/tree/cc812d31d4a9b05452a1b906b086f5417a4cbd4a/src/chatterbox/models/s3gen) | `cc812d31d4a9b05452a1b906b086f5417a4cbd4a` | Three additional Apache-2.0 file references in existing isolated S3Gen selection (seven total); root MIT and historical CosyVoice Apache notices reverified. Remaining mixed stack held. |
| [Optic Rift](https://github.com/Knapp-Kevin/optic-rift/tree/23ac7e4553ddc49a8d813c4af155238f036a0de3) | `23ac7e4553ddc49a8d813c4af155238f036a0de3` | 49 preliminary source files across frontend, Rust core and Python workers; effective published license absent at reviewed pin. Evaluation only. |
| [GameFactory-3A licensing clarification](https://github.com/OpenDCAI/GameFactory-3A/issues/121) | Existing pinned source | No upstream clarification received; unresolved VFX and motion material stays held. |

## S3Gen encoder provenance follow-up (2026-12-30)

| Upstream attribution | Exact historical pin / date | Verified license and disposition |
|---|---|---|
| [WeNet](https://github.com/wenet-e2e/wenet/tree/d2c41cb34258b4e696bc3e87f88b20ee76e4bae8) | `d2c41cb34258b4e696bc3e87f88b20ee76e4bae8` / 2022-06-12 | Apache-2.0 exact LICENSE and two corresponding file hashes; attribution evidence only |
| [ESPnet](https://github.com/espnet/espnet/tree/5410797ebc8c4db040a3c0e23eb47051ababe684) | `5410797ebc8c4db040a3c0e23eb47051ababe684` / 2020-08-01 | Apache-2.0 exact LICENSE, three source hashes and original copyright headers; attribution evidence only |
| [Chatterbox S3Gen](https://github.com/resemble-ai/chatterbox/tree/cc812d31d4a9b05452a1b906b086f5417a4cbd4a/src/chatterbox/models/s3gen) | Existing exact pin | Convolution and encoder layer now source-locked; nine selected files total, remaining mixed stack held. |

No standalone ESPnet or WeNet runtime dependency or new candidate scope introduced; historical provenance only.

## S3Gen transformer attribution follow-up (2026-12-30)

| Upstream attribution | Pin / date | Disposition |
|---|---|---|
| [Edward Dixon Snake](https://github.com/EdwardDixon/snake/tree/3d3cc95b82c43a885501720f87e4698f50965d99) | `3d3cc95b82c43a885501720f87e4698f50965d99` / 2021-02-07 | MIT exact LICENSE and historical activation source |
| [BigVGAN v1](https://github.com/NVIDIA/BigVGAN/tree/c79aa203b409e1fd52842552f09672189aaaa839) | `c79aa203b409e1fd52842552f09672189aaaa839` / 2023-02-22 | MIT exact root and Snake bundled LICENSE_2; complete normalized Snake class match |
| [Whisper v20231117](https://github.com/openai/whisper/tree/e58f28804528831904c3b6f2c0e473f346223433) | `e58f28804528831904c3b6f2c0e473f346223433` / 2023-11-17 | MIT exact root and model.py source provenance |
| [ESPnet #2816](https://github.com/espnet/espnet/pull/2816) | `4aa87ea8f4b51bad6655b79d56264975df499aa1` / 2021-02-19 | Apache-2.0 root and encoder positional source, Swish |
| Chatterbox | Existing exact pin | Four more transformer files; 13 total isolated source references in S3Gen selection. |

All new upstream entries are provenance only, not added runtime packages or discovery scope.

## S3Gen HiFi-GAN, XVector and Matcha attribution (2026-12-30)

| Upstream | Exact historical pin / date | Source-only provenance |
|---|---|---|
| [HiFi-GAN](https://github.com/jik876/hifi-gan/tree/4769534d45265d52a904b850da5a622601885777) | `4769534d45265d52a904b850da5a622601885777` / 2020-12-02 | MIT exact LICENSE; model/util source |
| [ParallelWaveGAN](https://github.com/kan-bayashi/ParallelWaveGAN/tree/22f097e14d02be8fc77bad1ac1cf9943424a08ae) | `22f097e14d02be8fc77bad1ac1cf9943424a08ae` / 2023-11-13 | MIT exact LICENSE; sine and HiFi-GAN model variants |
| [FunASR](https://github.com/alibaba-damo-academy/FunASR/tree/ab2148ec182db2b5d18d38f2dd690922d2cf56b8) | `ab2148ec182db2b5d18d38f2dd690922d2cf56b8` / 2025-05-26 | MIT exact LICENSE; CAMPPlus |
| [3D-Speaker](https://github.com/alibaba-damo-academy/3D-Speaker/tree/776734858f8d338fbcde7909df32f384e37b3a1a) | `776734858f8d338fbcde7909df32f384e37b3a1a` / 2025-05-22 | Apache-2.0 exact LICENSE and original DTDNN/layers copyrights |
| [Matcha-TTS](https://github.com/shivammehta25/Matcha-TTS/tree/256adc55d3219053d2d086db3f9bd9a4bde96fb1) | `256adc55d3219053d2d086db3f9bd9a4bde96fb1` / 2024-01-12 | MIT exact LICENSE; four files |
| [Glow-TTS](https://github.com/jaywalnut310/glow-tts/tree/13e997689d643410f5d9f1f9a73877ae85e19bc2) | `13e997689d643410f5d9f1f9a73877ae85e19bc2` / 2020-10-25 | MIT exact LICENSE; text encoder source lineage |
| [labml](https://github.com/labmlai/annotated_deep_learning_paper_implementations/tree/a0679ecd90b41b8e012995a6bdf095edae590b17) | `a0679ecd90b41b8e012995a6bdf095edae590b17` / 2024-01-12 | MIT exact license; rotary embedding |
| [Diffusers](https://github.com/huggingface/diffusers/tree/7f551e29ff4ad05615cb38530a8940811f9e5936) | `7f551e29ff4ad05615cb38530a8940811f9e5936` / 2023-12-27 | Apache-2.0 original LICENSE and attention-module copyright |
| Chatterbox S3Gen | Existing exact pin | Six additional files, 19 total in isolated mixed-license selection. No standalone runtime dependency or repository admission. |

Existing CosyVoice, ESPnet, BigVGAN and Snake evidence extended or retained; full dependency/model rights remain held.

## Chatterbox final S3Gen exclusions (2026-12-30)

| Candidate/source | Exact pin | Disposition |
|---|---|---|
| [Chatterbox S3Gen](https://github.com/resemble-ai/chatterbox/tree/cc812d31d4a9b05452a1b906b086f5417a4cbd4a/src/chatterbox/models/s3gen) | Existing pin | All eight formerly excluded Python files verified; complete 27-file mixed MIT/Apache-2.0 subtree now isolated as an inert source lock. |
| [LitGPT](https://github.com/Lightning-AI/litgpt/commit/74b8df0c3f07fc31d9d1a49e870a1f7955329ad8) | PR #823 merge | Exact Apache-2.0 LICENSE and historical MoE implementation; provenance only. |
| [Mistral source](https://github.com/mistralai/mistral-src/tree/b46d6de2ee5ba5a9dc6f8ecac2a8a38251377929) | Historical b46d6 | Exact Apache-2.0 LICENSE and MoE implementation; provenance only. |
| CosyVoice, Matcha-TTS, HiFi-GAN, WeNet, ESPnet | Existing verified pins | Additional exact source hashes and original MIT/Apache-2.0 notices used to support the final exclusions. |

No new star observations, dependencies or runtime activation. See [per-file evidence](docs/COMPONENT_ADMISSION.md#chatterbox-s3gen-full-source-boundary-2026-12-30). Whole Chatterbox distribution, model weights and voice/runtime rights remain held.

## Chatterbox final Python source qualification (2026-12-30)

| Repository | Exact revision | License and scope | Integration and prerequisites |
|---|---|---|---|
| [Chatterbox](https://github.com/resemble-ai/chatterbox/tree/cc812d31d4a9b05452a1b906b086f5417a4cbd4a) | Existing pin, version metadata 0.1.7 | MIT root exact notice, existing S3Gen mixed MIT/Apache-2.0 provenance retained; all 61 Python paths covered. 18 newly qualified, including training, TTS/VC orchestration, examples and regression test. | Five MIT subtree references plus one isolated mixed 44-file selection. No runtime, packaging, CI, weights, voices, demo media or dependency qualification. Python 3.10+ and exact dependency/model rights require separate review before execution. |

No new stars observation or discovery. See [exact scope and exclusions](docs/COMPONENT_ADMISSION.md#chatterbox-remaining-python-source-boundary-2026-12-30).

## GameFactory-3A and Optic Rift qualification follow-up (2026-12-30)

| Candidate | Exact pin | Result |
|---|---|---|
| [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5) | Existing pin | Three new Apache-2.0 file selections, 44 unique previously excluded sources. 64 scopes / 973 unique files. Exact root grant, no runtime or asset promotion; disputed shaders, rig_io.py and download wrappers remain held. |
| [Optic Rift](https://github.com/Knapp-Kevin/optic-rift/tree/23ac7e4553ddc49a8d813c4af155238f036a0de3) | Existing pin | Owner-selected Apache-2.0 patch prepared, but unpublished: upstream governance identity/preflight/CI/distinct review gates unmet; 49 candidate files still held. |

No new star observations. See [exact evidence](docs/COMPONENT_ADMISSION.md#gamefactory-3a-independent-remaining-source-selections-and-optic-rift-gate-2026-12-30).

## Scene geometry source and Optic publication evidence (2026-12-30)

| Candidate | Exact revision | Disposition |
|---|---|---|
| [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5) | Existing pin | Eleven additional Apache-2.0 source files in three isolated selections; 67 scopes / 984 unique files. No source downloader, runtime, vendor model, installer, input media or generated asset admitted. |
| [Tencent HunyuanWorld-Mirror](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/tree/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34) | Exact reviewed upstream pin | Community license and notice inspected; territory and other restrictions outside allowlist, vendor copied revision unresolved. External reference only; not a new component or dependency. |
| [Optic Rift](https://github.com/Knapp-Kevin/optic-rift/tree/23ac7e4553ddc49a8d813c4af155238f036a0de3) | Unchanged upstream pin | Owner-controlled license-only candidate tree verified, publication/CI/review pending. No source admitted. |

No new star observations. See [scope evidence](docs/COMPONENT_ADMISSION.md#independent-scene-helpers-and-exact-optic-publication-candidate-2026-12-30).

## Engine forwarding and complete MIT source scope evidence (2026-12-30)

| Candidate | Reviewed revision | Disposition |
|---|---|---|
| [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5) | Existing pin | Apache-2.0 20 CLI forwarding scripts admitted as isolated source references; 68 scopes / 1004 unique files. No installers, runtime or disputed shader/motion source. |
| [Sculta](https://github.com/wrong-nebula/sculta/tree/36d0cfe89252ebdfd3bd8918f3783af2e897d275) | Existing pin | MIT four additional complete source trees; CAD subtree held for ISO table provenance. |
| [Vecto3d](https://github.com/lakshaybhushan/vecto3d/tree/d8078ffb7df9e03c32bad0c58f6dad743b0bafd7) | Existing pin | MIT two additional complete source trees; stylesheet/UI template provenance, media and runtime held. |

No new star observations; existing runtime prerequisites unchanged. See [scope evidence](docs/COMPONENT_ADMISSION.md#engine-cli-wrappers-and-complete-mit-source-boundaries-2026-12-30).

## Independent geometry and engine helper scope evidence (2026-12-30)

| Candidate | Verified revision | Disposition |
|---|---|---|
| [Sculta](https://github.com/wrong-nebula/sculta/tree/36d0cfe89252ebdfd3bd8918f3783af2e897d275) | Existing MIT pin | Five complete source subtrees, 23 files. CAD ISO tables, print profiles and test fixture provenance held. |
| [Vecto3d](https://github.com/lakshaybhushan/vecto3d/tree/d8078ffb7df9e03c32bad0c58f6dad743b0bafd7) | Existing MIT pin | One recording-result modal source subtree. Shared UI/style provenance held. |
| [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5) | Existing Apache-2.0 pin | Two original Godot helper/documentation files in fully partitioned selection. 69 scopes / 1006 unique files. Shader ports, externally recovered game examples and other third-party provenance held. Issue #121 unanswered. |

Existing runtime prerequisites and star observations unchanged. See [scope evidence](docs/COMPONENT_ADMISSION.md#independent-geometry-assembly-and-original-engine-helper-source-2026-12-30).

## Targeted CAD, print, UI and shader provenance (2026-12-30)

| Candidate | Reviewed revision | Disposition |
|---|---|---|
| [Sculta](https://github.com/wrong-nebula/sculta/tree/36d0cfe89252ebdfd3bd8918f3783af2e897d275) | Existing MIT pin; pre-table revision `b5822a0` also inspected | Four-file print regression subtree admitted; CAD source/test tables and print profiles/implementation held. |
| [Vecto3d](https://github.com/lakshaybhushan/vecto3d/tree/d8078ffb7df9e03c32bad0c58f6dad743b0bafd7) | Existing MIT pin | Stylesheet subtree admitted with exact MIT derivative notices; shared UI held. |
| [shadcn/ui](https://github.com/shadcn-ui/ui/tree/84ec2f60790781ec7daaa72b54dc588bef207a20) | Historical comparator | Exact MIT LICENSE.md SHA-256 `1564074e13439397221ffd522e2e504d56561994a23d371aa5e3ad43e4f5423f`; all 63 mode-specific neutral declarations matched. Attribution only, not a new component or dependency. |
| [Magic UI](https://github.com/magicuidesign/magicui/tree/36c1270d6bd2c0b46104db9cd95402d81fbd5ffc) | Historical comparator | Exact MIT LICENSE.md SHA-256 `0147b84235ed916b8b4e89c1f80655351c5afe7d211b629be61f553a227b34ba`; rainbow animation/variables matched. Attribution only, not a new component or dependency. |
| [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5) | Existing Apache-2.0 pin | Shader provenance unresolved; no source promotion. Issue #121 unanswered. |

Existing star observations and runtime prerequisites unchanged. See [detailed evidence](docs/COMPONENT_ADMISSION.md#cad-print-ui-and-shader-provenance-resolution-2026-12-30).

## Upstream clarification and shader history (2026-12-30)

| Candidate | Reviewed pin | Disposition |
|---|---|---|
| [Sculta](https://github.com/wrong-nebula/sculta/tree/36d0cfe89252ebdfd3bd8918f3783af2e897d275) | Existing MIT pin | [#1001](https://github.com/wrong-nebula/sculta/issues/1001) submitted and verified; CAD/print implementation held. |
| [Vecto3d](https://github.com/lakshaybhushan/vecto3d/tree/d8078ffb7df9e03c32bad0c58f6dad743b0bafd7) | Existing MIT pin | [#43](https://github.com/lakshaybhushan/vecto3d/issues/43) submitted and verified; shared UI/brand graphics held. |
| [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5) | Existing Apache-2.0 pin | Seven shader blobs unchanged since VFX introduction `77abbea`; original UE material rights not established. Existing [#121](https://github.com/OpenDCAI/GameFactory-3A/issues/121) remains the clarification channel. No promotion. |

Existing source inventory, star observations and runtime prerequisites unchanged. See [exact history evidence](docs/COMPONENT_ADMISSION.md#authorized-upstream-clarification-and-exact-shader-history-2026-12-30).

## Targeted independent alternatives (2026-12-30)

Only capability gaps from the existing backlog; no broader discovery.

| Candidate | Stars (web snapshot) / last commit | Exact license | Capability / method / prerequisites |
|---|---|---|---|
| [Radix Primitives](https://github.com/radix-ui/primitives/tree/c86dc05ec93f24ef1a1475d551124abd7335365a) | ~20k / 2026-12-28 | MIT LICENSE, exact hash in lock | Label and select, 2 complete inert pinned source scopes; React and Radix peer dependencies not installed. Slider held. |
| [Khronos ToneMapping](https://github.com/KhronosGroup/ToneMapping/tree/180b1a7bddec33f73fe41712a2963cc3ad8e5547) | 119 (older snapshot) / 2026-10-06 | Apache-2.0 shader; CC BY 4.0 docs excluded; exact LICENSE.md, LICENSES/Apache-2.0.txt and REUSE mapping reviewed | 1 isolated GLSL selection; engine-specific integration and visual acceptance unqualified. |
| [JSCAD](https://github.com/jscad/OpenJSCAD.org/tree/c0c34d0e6db988acb19b00fd7eef389c9cfbced9) | ~3.3k / 2026-12-27 | MIT root LICENSE verified; derivative provenance held | Reference-only expansion/offset; Node and modeling dependencies not qualified. |
| [simple-linear-scale](https://github.com/tmcw-up-for-adoption/simple-linear-scale/tree/29d243115b2d8a9ece0c1b24e2a3de7ea294b7b2) | Not observed / 2015-08-24 | ISC declared, no exact LICENSE file | Derivative comparator only; excluded. |

See [exact admission boundaries](docs/COMPONENT_ADMISSION.md#independent-alternatives-and-clarification-window-2026-12-30).

## Geometry attribution and independent shader sources (2026-12-30)

| Repository / revision | Last commit | License and disposition | Prerequisites |
|---|---|---|---|
| [JSCAD](https://github.com/jscad/OpenJSCAD.org/tree/c0c34d0e6db988acb19b00fd7eef389c9cfbced9) | 2026-12-27 | MIT; 17-file pinned source scope, CSG comparator notices | Node/JSCAD modeling dependencies unqualified |
| [Historical JSCAD CSG](https://github.com/jscad/csg.js/tree/054604309613a40b500f040169b8cd8ed9413343) (~220 stars) | 2019-06-21 | Exact MIT LICENSE; historical attribution only | Not installed |
| [Original CSG](https://github.com/evanw/csg.js/tree/a8512afbac3cf503195870f7ef11c0a32f36c6d4) (~1.9k stars) | 2012-08-19 | Exact MIT LICENSE; original-author attribution only | Not installed |
| [VatBaker](https://github.com/fuqunaga/VatBaker/tree/9c5f1ca35200557d45df855f60e7b89105cbb7e2) | 2025-03-03 | Exact MIT package/root, separately licensed example asset excluded; 6-file pin | Unity 2021.3 and separately supplied VAT textures |
| [Godot demos](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e) | 2026-12-11 | Exact MIT LICENSE.md; 22-file screen-shader pin | Godot, separate texture rights |
| [WebGPU SPH](https://github.com/MehdiSaffar/webgpu-sph/tree/2fa3c0dfac5022becca64c43733ece47f9130c52) (1 star snapshot) | 2024-04-18 | Exact MIT and historical Lague MIT notices; 2-file pin | WebGPU, supporting simulation dependencies |
| [Sebastian Lague Fluid-Sim](https://github.com/SebLague/Fluid-Sim/tree/2713e8a14fa7e38f0c2e027075c92ee2eeee53f2) (~1.3k stars repository snapshot) | 2023-12-24 reviewed revision | Exact MIT; 6-file pin | Unity 2022.3, GPU and separate dispatch/buffers |
| [David Li Fluid](https://github.com/dli/fluid/tree/ac3ee551ee33caaf4c0aa38da21e2be5562fd5ab) | 2016-06-29 | Exact MIT root, unidentified FXAA origin; held | WebGL |
| [jeantimex/fluid](https://github.com/jeantimex/fluid/tree/9daf3ae2add7dedc3eadcc10da5e4a44ef1b771f) | 2026-04-16 | Exact MIT LICENSE.txt, wider shader review not completed; held | WebGPU |

Star snapshots not observed for all sources; no inferred figures. Additional web-screened candidates with no exact license audit (including GPL-labeled GPU-Fluid-Experiments and unlicensed-labeled fluidwebgl) were not selected. See [scoped admission evidence](docs/COMPONENT_ADMISSION.md#jscad-provenance-resolution-and-targeted-vfx-alternatives-2026-12-30).

## Independent CAD tolerance, print profile and fluid alternatives (2026-12-30)

| Repository and exact revision | Reviewed commit date | Exact license / disposition | Runtime prerequisites (not qualified) |
|---|---|---|---|
| [smclib](https://github.com/jaroslsv/smclib/tree/695764a9da3883d68ffcd4a142c2d711239beeb6) | 2026-12-12 | MIT LICENSE; four-file source-only pin | Python 3.14+, NumPy, SciPy, Matplotlib |
| [Kiri:Moto](https://github.com/GridSpace/grid-apps/tree/d138275bbe9d4e4030d8cb8b2dcf66607da9295a) | 2026-07-26 | MIT license.md; four-file source-only pin, no vendor/device library | Browser/JS application dependencies |
| [jeantimex/fluid](https://github.com/jeantimex/fluid/tree/9daf3ae2add7dedc3eadcc10da5e4a44ef1b771f) | 2026-04-16 | MIT LICENSE.txt; 11-file 2D WGSL pin, exact historical Lague and David Li notices | WebGPU host, buffers/dispatch |
| [CADCLAW](https://github.com/sunnyday-technologies/CADCLAW/tree/7cb3e35f3976fb420301560330cc3c717d6dcda3) | 2026-12-26 | MIT LICENSE; held broad package/material/tolerance provenance | Python/CAD libraries |
| [tolstack](https://github.com/juw12/tolstack/tree/8adb7c19093cc0e510fab77c4e2069a119e835eb) | 2026-12-24 | MIT LICENSE; held flat fits/data boundary | Python |
| [EasyStackup](https://github.com/robertdosa/EasyStackup/tree/007cef8b02e2a367bb10b5f37d5064d2fde27462) | 2026-09-07 | MIT LICENSE; held ISO 286 table provenance | Python |
| [Mechanical Tolerance Analyzer](https://github.com/Henrik-Thorwaldsson/mechanical-tolerance-analyzer/tree/590a7f61fcf04043852bef0668b49f317db668e4) | 2026-08-16 | MIT LICENSE; held flat ISO 13920/2768/286 source | Google Sheets/Apps Script |
| [toljax](https://github.com/Lulzx/toljax/tree/d23618b63c1f6e850195e2068fcdbb118e74d448) | 2026-10-30 | MIT LICENSE; held ASME-derived method provenance review | Python/JAX |
| [glsl-fxaa](https://github.com/mattdesl/glsl-fxaa/tree/6cf589554e182fc50ef8ec962e4550184cf4c940) | 2015-10-23 | MIT LICENSE.md; comparator only, earlier Geeks3D/Ronacher rights unresolved | WebGL/GLSL |

Stars not observed for these exact candidates; none inferred. All admissions are complete inert source-directory references (not Gitlinks or installed packages). See [admission evidence](docs/COMPONENT_ADMISSION.md#independent-tolerance-print-configuration-and-2d-fluid-alternatives-2026-12-30).

## FXAA provenance and 3D fluid alternatives (2026-12-30)

| Repository and exact revision | Reviewed commit date | Exact license / disposition | Runtime prerequisites (not qualified) |
|---|---|---|---|
| [webgl-meincraft](https://github.com/mitsuhiko/webgl-meincraft/tree/d1248270012e76ac92311c804c1c83c6438260d2) | 2012-01-11 | BSD-3-Clause LICENSE; comparator only; FXAA shader credits Geeks3D, whose original grant unresolved | WebGL |
| [Fluid-Sim historical](https://github.com/SebLague/Fluid-Sim/tree/2713e8a14fa7e38f0c2e027075c92ee2eeee53f2) | 2023-12-24 | MIT LICENSE; complete six-file 3D compute source pin | Unity 2022.3/GPU |
| [Harrison Martin MPM](https://github.com/harri665/MPM/tree/c8db8260fbb90c0c6266e56bf946e63adcfe0a89) | 2026-10-21 | MIT LICENSE; two six-file source pins | OpenGL 4.4 compute or WebGPU; host buffers/dispatch |
| [Trinity](https://github.com/jamportz/Trinity/tree/a019599f4ab7a8de7b6d138fc87093e53b6d6424) | 2026-12-16 | MIT LICENSE; 22-file shader directory held pending GPU Gems and volume-rendering provenance | WebGL |
| [Blub](https://github.com/Wumpf/blub/tree/939f346cf3a8e2173834d46fe6979ae42a0d4cc2) | 2022-12-17 | MIT LICENSE; 28-file simulation directory held for pressure solver provenance | Rust/wgpu/GPU |
| [WaterBall](https://github.com/matsuoka-601/WaterBall/tree/94130dced92b083ece104ff8fbaf559949d86635) | 2025-02-22 | MIT LICENSE; eight-file MLS-MPM directory held for guide-derived source provenance | WebGPU/TypeScript |
| [libfluid](https://github.com/lukedan/libfluid/tree/cb78d82a34b3d01d3278ef39274a0b4ce72bcde8) | 2021-08-27 | Apache-2.0 LICENSE.txt; no isolated source partition qualified | C++/CMake; third-party deps |

Stars were not observed at exact candidate revisions; no inferred figures. All admissions are inert source-only subtree pins. See [qualification evidence](docs/COMPONENT_ADMISSION.md#historical-fxaa-chain-and-independent-3d-fluid-shaders-2026-12-30).

## WaterBall, Trinity, Blub and libfluid follow-up (2026-12-30)

| Repository / exact revision | Reviewed commit date | Exact license / disposition | Prerequisites |
|---|---|---|---|
| [WaterBall](https://github.com/matsuoka-601/WaterBall/tree/94130dced92b083ece104ff8fbaf559949d86635) | 2025-02-22 | MIT LICENSE; eight-file MLS-MPM source pin, original MIT notice retained | WebGPU/TypeScript, host unqualified |
| [incremental_mpm](https://github.com/nialltl/incremental_mpm/tree/2c4659230ec1added189913da11ed67f182f5b4d) | 2019-04-29 | MIT LICENSE, historical comparator only | Unity, not installed |
| [libfluid](https://github.com/lukedan/libfluid/tree/cb78d82a34b3d01d3278ef39274a0b4ce72bcde8) | 2021-08-27 | Apache-2.0 LICENSE.txt; 3-file MAC-only isolated selection in two partitions; pressure/FLIP held | C++/CMake, unqualified |
| [GridFluidSim3D](https://github.com/rlguy/GridFluidSim3D/tree/5dbd0ca028fc6a7ec8d9e9db56501a814c0f09f1) | 2017-10-24 | Zlib LICENSE.md; comparator only, outside allowlist | C++ |
| [apic2d historical](https://github.com/nepluno/apic2d/tree/89c3074d171be3aed73344b6be016211b2e7abf5) | 2021-08-27 | Apache-2.0 LICENSE; comparator only | C++ |
| [shiokaze](https://github.com/ryichando/shiokaze/tree/d8c16046884f2ba3903c215d357bce54a35fd235) | 2023-09-16 | No controlling root LICENSE; cited earlier source not qualified | C++ |
| [Trinity](https://github.com/jamportz/Trinity/tree/a019599f4ab7a8de7b6d138fc87093e53b6d6424) | 2026-12-16 | MIT LICENSE; held attributed PRNG provenance | WebGL |
| [Blub](https://github.com/Wumpf/blub/tree/939f346cf3a8e2173834d46fe6979ae42a0d4cc2) | 2022-12-17 | MIT LICENSE; simulation and screen shader scopes held | Rust/wgpu |
| [gpu-fluid](https://github.com/tunabrain/gpu-fluid/tree/9a4fe4a0c1bd59e95d32a339d988fbf18356ca15) | 2013-08-02 | Zlib LICENSE; comparator only, outside allowlist | OpenGL |
| [WebGL-PIC-FLIP-Fluid](https://github.com/austinEng/WebGL-PIC-FLIP-Fluid/tree/4f03fb817024f9595f48a832fc162bec02bae2c9) | 2026-12-17 | No tracked LICENSE at reviewed pin, comparator only | WebGL |

Stars not observed at exact pinned revisions. See [admission evidence](docs/COMPONENT_ADMISSION.md#waterball-derivative-resolution-and-libfluid-isolated-mac-grid-2026-12-30).

## Fluid source boundary follow-up (2026-12-31)

| Repository / exact revision | Reviewed commit date | License / disposition | Prerequisites |
|---|---|---|---|
| [Blub](https://github.com/Wumpf/blub/tree/939f346cf3a8e2173834d46fe6979ae42a0d4cc2) | 2022-12-17 | Exact MIT LICENSE; complete two-file voxelize source pin; other shader directories held | Rust/wgpu/GPU, not qualified |
| [libfluid](https://github.com/lukedan/libfluid/tree/cb78d82a34b3d01d3278ef39274a0b4ce72bcde8) | 2021-08-27 | Exact Apache-2.0 LICENSE.txt; seven files in two complete isolated partitions; pressure and meshing held | C++/CMake, dependencies unqualified |
| [Shiokaze cited source](https://github.com/ryichando/shiokaze/blob/53997a4dcaee9ae8c55dcdbd9077f95f1f6c052a/src/flip/macnbflip3.cpp) | Historical cited pin | Exact MIT-style file-level notice, comparator only; no root LICENSE | C++, not installed |
| [Trinity](https://github.com/jamportz/Trinity/tree/a019599f4ab7a8de7b6d138fc87093e53b6d6424) | 2026-12-16 | MIT root; prior PRNG provenance hold remains | WebGL |

See [qualification details](docs/COMPONENT_ADMISSION.md#fluid-provenance-follow-up-and-bounded-solver-admission-2026-12-31). No star snapshots inferred.

## Repository-wide admission reconciliation (2026-12-31)

| Candidate | Known stars/date | Verified license and scope | Integration / prerequisites |
|---|---|---|---|
| [Resource2Skill](https://github.com/microsoft/Resource2Skill/tree/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866/domains/blender) | 672 (Dec 29 snapshot); 2026-12-02 pin | [MIT LICENSE](https://github.com/microsoft/Resource2Skill/blob/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866/LICENSE); complete 11-file Blender domain | Locked source-only skill distillation/retrieval reference. In-process bpy, arbitrary-code execution, generated skill/media corpus, full dependencies and runtime excluded. |
| [Optic Rift](https://github.com/Knapp-Kevin/optic-rift/tree/23ac7e4553ddc49a8d813c4af155238f036a0de3) | Main rechecked Dec 31 | No published controlling grant at unchanged pin | Held pending owner-controlled Apache-2.0 publication. |

Unresolved fluid source provenance deferred as directed. Check the [clarification calendar](docs/EXTERNAL_REFERRALS.md#upstream-clarification-window-and-independent-alternatives) for verified upstream issue status.

## Targeted lifecycle discovery (2026-12-31)

Exact source revisions below; star counts not obtained in this pass. Root grant screening is not scoped source clearance. No beneficiary-project references.

| Repository | Exact pin / commit date | License evidence | Capability / disposition / prerequisites |
|---|---|---|---|
| [Skillz](https://github.com/Knapp-Kevin/skillz/tree/994c1d3ca0a1d207b29026a148b175ae70f14434) | 994c1d3ca0a1d207b29026a148b175ae70f14434 / 2026-12-24 | MIT exact root and three package-local LICENSE files | Three authored reference-only packages, 21 files; agent host optional, no automatic activation. |
| [Ink](https://github.com/inkle/ink/tree/4011b8c0a01828c61dd2331613c1038a3a5f294b) | 4011b8c0a01828c61dd2331613c1038a3a5f294b / 2026-11-16 | [MIT LICENSE.txt](https://github.com/inkle/ink/blob/4011b8c0a01828c61dd2331613c1038a3a5f294b/LICENSE.txt) | 35-file source scope; C#/.NET runtime remains unqualified. |
| [LDtk](https://github.com/deepnight/ldtk/tree/2b7b5512f2f88fa281cb6492debbb26ead7838d4) | 2b7b5512f2f88fa281cb6492debbb26ead7838d4 / 2026-10-06 | [MIT LICENSE](https://github.com/deepnight/ldtk/blob/2b7b5512f2f88fa281cb6492debbb26ead7838d4/LICENSE) | 7-file level definition scope; Haxe/Electron editor and assets not admitted. |
| [Meshoptimizer](https://github.com/zeux/meshoptimizer/tree/f098fa617d9e063e47b1729a05bd15ba6e1db9e7) | f098fa617d9e063e47b1729a05bd15ba6e1db9e7 / 2026-12-30 | [MIT LICENSE.md](https://github.com/zeux/meshoptimizer/blob/f098fa617d9e063e47b1729a05bd15ba6e1db9e7/LICENSE.md) | Mesh simplification, meshlets, codecs; source attribution held, C++ runtime not tested. |
| [xatlas](https://github.com/jpcy/xatlas/tree/f700c7790aaa030e794b52ba7791a05c085faf0c) | f700c7790aaa030e794b52ba7791a05c085faf0c / 2022-07-26 | [MIT LICENSE](https://github.com/jpcy/xatlas/blob/f700c7790aaa030e794b52ba7791a05c085faf0c/LICENSE) | UV unwrapping; source includes third-party notices and unresolved code antecedents; no admission. |
| [Recast Navigation](https://github.com/recastnavigation/recastnavigation/tree/b4acaf060c35b1358733a6476f511097c87743f8) | b4acaf060c35b1358733a6476f511097c87743f8 / 2026-12-28 | [Zlib License.txt](https://github.com/recastnavigation/recastnavigation/blob/b4acaf060c35b1358733a6476f511097c87743f8/License.txt) | Navigation meshes, pathfinding; separate external evaluation, C++ and rights review; no bundling. |
| [miniaudio](https://github.com/mackron/miniaudio/tree/877ea4a7c2601c7b0f2a44e83dfac42e6470fea6) | 877ea4a7c2601c7b0f2a44e83dfac42e6470fea6 / 2026-10-31 | [Unlicense OR MIT-0 LICENSE](https://github.com/mackron/miniaudio/blob/877ea4a7c2601c7b0f2a44e83dfac42e6470fea6/LICENSE) | Audio runtime, external evaluation only; C and platform audio dependencies. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp/tree/08b5e678f21599aaee453a555ee0007fb18d773e) | 08b5e678f21599aaee453a555ee0007fb18d773e / 2026-12-31 | [MIT LICENSE](https://github.com/ggml-org/llama.cpp/blob/08b5e678f21599aaee453a555ee0007fb18d773e/LICENSE) | Local NPC inference; root verified, native dependency/model/runtime qualification pending. |
| [Dear ImGui](https://github.com/ocornut/imgui/tree/34e18a4b854a19f7fe8bb4e1185d3e332ab0950f) | 34e18a4b854a19f7fe8bb4e1185d3e332ab0950f / 2026-12-23 | [MIT LICENSE.txt](https://github.com/ocornut/imgui/blob/34e18a4b854a19f7fe8bb4e1185d3e332ab0950f/LICENSE.txt) | Debug and editor tooling; scoped source/embedded dependency audit pending. |
| [Yarn Spinner](https://github.com/YarnSpinnerTool/YarnSpinner/tree/be40c83ca03812590194fde354d216a44311c0c9) | be40c83ca03812590194fde354d216a44311c0c9 / 2026-12-23 | [MIT LICENSE.md](https://github.com/YarnSpinnerTool/YarnSpinner/blob/be40c83ca03812590194fde354d216a44311c0c9/LICENSE.md) | Dialogue authoring; source and .NET/compiler dependency review pending. |
| [raylib](https://github.com/raysan5/raylib/tree/3a181c15ec7ce62c049458e36e0ff074b0475ab4) | 3a181c15ec7ce62c049458e36e0ff074b0475ab4 / 2026-12-31 | [Zlib LICENSE](https://github.com/raysan5/raylib/blob/3a181c15ec7ce62c049458e36e0ff074b0475ab4/LICENSE) | Native prototyping; external evaluation only, C and platform dependencies. |
| [stb](https://github.com/nothings/stb/tree/21866938dc8288aec83f31bb02e655a0d3847cd7) | 21866938dc8288aec83f31bb02e655a0d3847cd7 / 2026-12-11 | [LICENSE](https://github.com/nothings/stb/blob/21866938dc8288aec83f31bb02e655a0d3847cd7/LICENSE): most libraries MIT OR public domain | Image/font processing; exact file-level MIT option and derivative review needed. |
| [ozz-animation](https://github.com/guillaumeblanc/ozz-animation/tree/744eb9d99f606eda849acb0b1204f7a3dc20bca1) | 744eb9d99f606eda849acb0b1204f7a3dc20bca1 / 2026-08-01 | [MIT LICENSE.md](https://github.com/guillaumeblanc/ozz-animation/blob/744eb9d99f606eda849acb0b1204f7a3dc20bca1/LICENSE.md) | Skeletal animation; exact scoped C++ source, dependencies and runtime pending. |
| [PathFinding.js](https://github.com/qiao/PathFinding.js/tree/2904a9afba483c02b5a61eb60fefd63e9b2db78c) | 2904a9afba483c02b5a61eb60fefd63e9b2db78c / 2023-07-17 | Exact LICENSE retrieval not yet successful | Grid pathfinding; held, no install. |
| [Tiled](https://github.com/mapeditor/tiled/tree/16425af0e532cfdc64b067a6e05ffbcbe035cd45) | 16425af0e532cfdc64b067a6e05ffbcbe035cd45 / 2026-12-20 | Exact LICENSE retrieval not yet successful | Tilemaps; held pending actual license review. |
| [Jolt Physics](https://github.com/jrouwe/JoltPhysics/tree/294d99a680c085d9afcd398a8e38c84854e249eb) | 294d99a680c085d9afcd398a8e38c84854e249eb / 2026-12-30 | [MIT LICENSE](https://github.com/jrouwe/JoltPhysics/blob/294d99a680c085d9afcd398a8e38c84854e249eb/LICENSE) | Rigid body physics; scoped source and dependencies pending. |

A proposed godot-navigation repository lookup did not resolve an exact revision; not a candidate admission.

## Five-layer source qualification (2026-12-31)

Star counts not re-observed; date reflects verified exact Git pin. Current root candidate is not a promise of source-wide clearance.

| Upstream candidate | Exact revision / date | License and source boundary | Integration / runtime prerequisites |
|---|---|---|---|
| [ozz-animation](https://github.com/guillaumeblanc/ozz-animation/tree/744eb9d99f606eda849acb0b1204f7a3dc20bca1) | 744eb9d99f606eda849acb0b1204f7a3dc20bca1 / 2026-08-01 | [MIT LICENSE.md](https://github.com/guillaumeblanc/ozz-animation/blob/744eb9d99f606eda849acb0b1204f7a3dc20bca1/LICENSE.md); 15-file runtime headers | Inert reference, current IK implementation held; C++ and dependencies external. |
| [ozz-animation 0.8.0](https://github.com/guillaumeblanc/ozz-animation/tree/4866bf95cf2bcbd53db04be9f6c75b3dff3c8d22) | 4866bf95cf2bcbd53db04be9f6c75b3dff3c8d22 / 2016-03-09 | [MIT LICENSE.md](https://github.com/guillaumeblanc/ozz-animation/blob/4866bf95cf2bcbd53db04be9f6c75b3dff3c8d22/LICENSE.md); 14 files in source and matching headers | Historical sampling/blending only, C++ runtime not tested. |
| [Jolt Physics](https://github.com/jrouwe/JoltPhysics/tree/294d99a680c085d9afcd398a8e38c84854e249eb) | 294d99a680c085d9afcd398a8e38c84854e249eb / 2026-12-30 | [MIT LICENSE](https://github.com/jrouwe/JoltPhysics/blob/294d99a680c085d9afcd398a8e38c84854e249eb/LICENSE); 47 source files in three scopes | Rigid body, characters, broadphase; C++ and other dependencies unqualified. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp/tree/ffb7903aa2c2712de3d93f150581302a0ab1b04b) | ffb7903aa2c2712de3d93f150581302a0ab1b04b / 2026-12-31 | [MIT LICENSE](https://github.com/ggml-org/llama.cpp/blob/ffb7903aa2c2712de3d93f150581302a0ab1b04b/LICENSE); 12 example/grammar files | NPC local chat/structured output reference; runtime and model rights not cleared. |
| [EasyStar.js](https://github.com/prettymuchbryce/easystarjs/tree/10615147add3af46f76a5d86ee7b7e7bebf83ac5) | 10615147add3af46f76a5d86ee7b7e7bebf83ac5 / 2020-11-18 | [MIT LICENSE](https://github.com/prettymuchbryce/easystarjs/blob/10615147add3af46f76a5d86ee7b7e7bebf83ac5/LICENSE); three src files | A* grid source; JS heap dependency external. |
| [PathFinding.js](https://github.com/qiao/PathFinding.js/tree/2904a9afba483c02b5a61eb60fefd63e9b2db78c) | 2904a9afba483c02b5a61eb60fefd63e9b2db78c / 2023-07-17 UTC | MIT text in README, no standalone LICENSE in tree | Held under strict license-file gate. |
| [three-pathfinding](https://github.com/donmccurdy/three-pathfinding/tree/b55cd7e825c5bd01965083f2543b13048a7d4127) | b55cd7e825c5bd01965083f2543b13048a7d4127 / 2026-10-05 | [MIT LICENSE](https://github.com/donmccurdy/three-pathfinding/blob/b55cd7e825c5bd01965083f2543b13048a7d4127/LICENSE); derivative polygon-test grant held | Navigation meshes; Three.js and derivative review pending. |
| [glTF Transform](https://github.com/donmccurdy/glTF-Transform/tree/18cd42c548ffce8b7697fada34bd334816a86c33) | 18cd42c548ffce8b7697fada34bd334816a86c33 / 2026-12-29 | [MIT LICENSE.md](https://github.com/donmccurdy/glTF-Transform/blob/18cd42c548ffce8b7697fada34bd334816a86c33/LICENSE.md) plus package licenses; 38 files | IO, properties, three compression/instancing metadata or marshaling scopes; Node/JS codec dependencies held. |
| [Meshoptimizer v0.12](https://github.com/zeux/meshoptimizer/tree/a2cb4feef2bea20a326d30c2715da631d09a069c) | a2cb4feef2bea20a326d30c2715da631d09a069c / 2019-07-25 | [MIT LICENSE.md](https://github.com/zeux/meshoptimizer/blob/a2cb4feef2bea20a326d30c2715da631d09a069c/LICENSE.md); external code antecedents held | Historical source inspected, no codec admission. |

No current feature/runtime expansion. See the admission register for exact scopes and exclusions.

## Behavior, world generation, networking and testing (2026-12-31)

Exact Git revisions and controlling license files inspected; star counts not re-observed.

| Candidate | Exact revision / date | Verified license and selected source | Integration / prerequisites |
|---|---|---|---|
| [beehave](https://github.com/bitbrain/beehave/tree/fe589153fa780a3f88989578ceb5f539afffb7c2) | fe589153fa780a3f88989578ceb5f539afffb7c2 / 2026-09-20 | [MIT LICENSE](https://github.com/bitbrain/beehave/blob/fe589153fa780a3f88989578ceb5f539afffb7c2/LICENSE); 1 complete scopes, 58 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [limboai](https://github.com/limbonaut/limboai/tree/fb3ff803e97c0f0fd49f57c9b7ffb1f949f2c048) | fb3ff803e97c0f0fd49f57c9b7ffb1f949f2c048 / 2026-12-21 | [MIT LICENSE.md](https://github.com/limbonaut/limboai/blob/fb3ff803e97c0f0fd49f57c9b7ffb1f949f2c048/LICENSE.md); 1 complete scopes, 88 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [BehaviorTree.CPP](https://github.com/BehaviorTree/BehaviorTree.CPP/tree/4a4d1ca18c2fba690e950ec2ef0a883c49162346) | 4a4d1ca18c2fba690e950ec2ef0a883c49162346 / 2026-12-14 | [MIT LICENSE](https://github.com/BehaviorTree/BehaviorTree.CPP/blob/4a4d1ca18c2fba690e950ec2ef0a883c49162346/LICENSE); 4 complete scopes, 47 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [FastNoiseLite](https://github.com/Auburn/FastNoiseLite/tree/785f37a9ad76e283586a379675085f2063ae03f7) | 785f37a9ad76e283586a379675085f2063ae03f7 / 2026-06-21 | [MIT LICENSE](https://github.com/Auburn/FastNoiseLite/blob/785f37a9ad76e283586a379675085f2063ae03f7/LICENSE); 9 complete scopes, 16 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [DeBroglie](https://github.com/BorisTheBrave/DeBroglie/tree/27b37fa7a54f7c532b52634622f36eddd2a3c7da) | 27b37fa7a54f7c532b52634622f36eddd2a3c7da / 2025-12-21 | [MIT LICENSE.txt](https://github.com/BorisTheBrave/DeBroglie/blob/27b37fa7a54f7c532b52634622f36eddd2a3c7da/LICENSE.txt); 3 complete scopes, 36 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [colyseus](https://github.com/colyseus/colyseus/tree/0af533733a63f141b77fdfef45ea3376209a6d18) | 0af533733a63f141b77fdfef45ea3376209a6d18 / 2026-12-31 | [MIT LICENSE](https://github.com/colyseus/colyseus/blob/0af533733a63f141b77fdfef45ea3376209a6d18/LICENSE); 8 complete scopes, 24 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [schema](https://github.com/colyseus/schema/tree/82fffb5c48b0dcb3ec2613773fc822933c6d87b3) | 82fffb5c48b0dcb3ec2613773fc822933c6d87b3 / 2026-12-09 | [MIT LICENSE](https://github.com/colyseus/schema/blob/82fffb5c48b0dcb3ec2613773fc822933c6d87b3/LICENSE); 3 complete scopes, 34 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [enet](https://github.com/lsalzman/enet/tree/5aa1b688acc939f315307eb5e59df109638dbcdd) | 5aa1b688acc939f315307eb5e59df109638dbcdd / 2026-12-21 | [MIT LICENSE](https://github.com/lsalzman/enet/blob/5aa1b688acc939f315307eb5e59df109638dbcdd/LICENSE); 1 complete scopes, 9 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [gdUnit4](https://github.com/MikeSchulze/gdUnit4/tree/264f025235efb8e77024795fb555132c32291890) | 264f025235efb8e77024795fb555132c32291890 / 2026-12-28 | [MIT LICENSE](https://github.com/MikeSchulze/gdUnit4/blob/264f025235efb8e77024795fb555132c32291890/LICENSE); 6 complete scopes, 62 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [Gut](https://github.com/bitwes/Gut/tree/cf45f668709d988346e766afee916d4169a9283b) | cf45f668709d988346e766afee916d4169a9283b / 2026-08-18 | [MIT addons/gut/LICENSE.md](https://github.com/bitwes/Gut/blob/cf45f668709d988346e766afee916d4169a9283b/addons/gut/LICENSE.md); 2 complete scopes, 11 files | Inert locks only; upstream engine/compiler/dependencies external. |
| [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse/tree/de7d22e705e816b62b4d613199d0463820fcaef3) | de7d22e705e816b62b4d613199d0463820fcaef3 / 2026-03-21 | [MIT LICENSE](https://github.com/mxgmn/WaveFunctionCollapse/blob/de7d22e705e816b62b4d613199d0463820fcaef3/LICENSE); comparator for DeBroglie algorithm credit | No WFC repository admission; source/data boundary held. |
| [iv4xr-framework](https://github.com/iv4xr-project/iv4xr-framework/tree/dfb19c614d080729fa7cd9b4cc2f8fa4ac488376) | dfb19c614d080729fa7cd9b4cc2f8fa4ac488376 / 2023-01-07 | [LICENSE](https://github.com/iv4xr-project/iv4xr-framework/blob/dfb19c614d080729fa7cd9b4cc2f8fa4ac488376/LICENSE) defers decision and separates subproject licensing | Held; no controlling permissive grant. |

Colyseus Schema encoding cites notepack; independent upstream grant retrieval failed, so that subtree remains held. No runtime tests or full-repository clearance implied.

## Quest, ability/inventory, material, accessibility, localization and packaging (2026-12-31)

Exact revision and controlling license inspected; star counts not re-observed.

| Candidate | Exact revision / date | Verified license and selected source | Integration / prerequisites |
|---|---|---|---|
| [quest-manager](https://github.com/Rubonnek/quest-manager/tree/8fe88bc8a415d0b57e32a11b6114518e6d62ff6d) | 8fe88bc8a415d0b57e32a11b6114518e6d62ff6d / 2026-06-07 | [MIT LICENSE](https://github.com/Rubonnek/quest-manager/blob/8fe88bc8a415d0b57e32a11b6114518e6d62ff6d/LICENSE); 2 scopes, 6 files | Inert source locks; isolated where Apache-2.0; no runtime or dependencies. |
| [godot-gameplay-systems](https://github.com/OctoD/godot-gameplay-systems/tree/9349931cc7a5f3cb748c7f820b4073f2e31fc981) | 9349931cc7a5f3cb748c7f820b4073f2e31fc981 / 2025-06-06 | [MIT LICENSE](https://github.com/OctoD/godot-gameplay-systems/blob/9349931cc7a5f3cb748c7f820b4073f2e31fc981/LICENSE); 10 scopes, 47 files | Inert source locks; isolated where Apache-2.0; no runtime or dependencies. |
| [inventory-system](https://github.com/expressobits/inventory-system/tree/4718764b8f890d380cf0a553578fbdf38cfada05) | 4718764b8f890d380cf0a553578fbdf38cfada05 / 2026-12-23 | [MIT LICENSE](https://github.com/expressobits/inventory-system/blob/4718764b8f890d380cf0a553578fbdf38cfada05/LICENSE); 4 scopes, 34 files | Inert source locks; isolated where Apache-2.0; no runtime or dependencies. |
| [butler](https://github.com/itchio/butler/tree/92d7dd6bad8d9db11d9b23dcf8a9d0c1f3a11a1b) | 92d7dd6bad8d9db11d9b23dcf8a9d0c1f3a11a1b / 2026-12-15 | [MIT LICENSE](https://github.com/itchio/butler/blob/92d7dd6bad8d9db11d9b23dcf8a9d0c1f3a11a1b/LICENSE); 4 scopes, 4 files | Inert source locks; isolated where Apache-2.0; no runtime or dependencies. |
| [webgl-noise](https://github.com/ashima/webgl-noise/tree/6abed1e77ed1e18b181627c35f688eb30c9fe75e) | 6abed1e77ed1e18b181627c35f688eb30c9fe75e / 2024-11-15 | [MIT LICENSE](https://github.com/ashima/webgl-noise/blob/6abed1e77ed1e18b181627c35f688eb30c9fe75e/LICENSE); 1 scopes, 13 files | Inert source locks; isolated where Apache-2.0; no runtime or dependencies. |
| [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX/tree/174e43a861220ef45e44b6dbfc7bd27c32ddefa9) | 174e43a861220ef45e44b6dbfc7bd27c32ddefa9 / 2026-12-28 | [Apache-2.0 LICENSE](https://github.com/AcademySoftwareFoundation/MaterialX/blob/174e43a861220ef45e44b6dbfc7bd27c32ddefa9/LICENSE); 1 scopes, 36 files | Inert source locks; isolated where Apache-2.0; no runtime or dependencies. |
| [fluent.js](https://github.com/projectfluent/fluent.js/tree/9a925d2a38b893be735ff4429be8ad62132a204d) | 9a925d2a38b893be735ff4429be8ad62132a204d / 2026-01-10 | [Apache-2.0 LICENSE](https://github.com/projectfluent/fluent.js/blob/9a925d2a38b893be735ff4429be8ad62132a204d/LICENSE); 2 scopes, 16 files | Inert source locks; isolated where Apache-2.0; no runtime or dependencies. |
| [accesskit](https://github.com/AccessKit/accesskit/tree/e3d1bcfb7e71853f182666d8bd9d8c4cdc0bad63) | e3d1bcfb7e71853f182666d8bd9d8c4cdc0bad63 / 2026-12-21 | [Apache-2.0 LICENSE-APACHE](https://github.com/AccessKit/accesskit/blob/e3d1bcfb7e71853f182666d8bd9d8c4cdc0bad63/LICENSE-APACHE); 1 scopes, 2 files | Inert source locks; isolated where Apache-2.0; no runtime or dependencies. |
| [tracery](https://github.com/galaxykate/tracery/tree/11db07cb8e3564477de7b9d1eef0b5bb5bd6f391) | 11db07cb8e3564477de7b9d1eef0b5bb5bd6f391 / 2024-11-03 | [Apache-2.0 LICENSE.MD](https://github.com/galaxykate/tracery/blob/11db07cb8e3564477de7b9d1eef0b5bb5bd6f391/LICENSE.MD); 1 scopes, 10 files | Inert source locks; isolated where Apache-2.0; no runtime or dependencies. |
| [i18next](https://github.com/i18next/i18next/tree/979d0bd334acaab6d355d2415ce5cb78e0444367) | 979d0bd334acaab6d355d2415ce5cb78e0444367 / 2026-12-25 | [MIT LICENSE](https://github.com/i18next/i18next/blob/979d0bd334acaab6d355d2415ce5cb78e0444367/LICENSE); deferred promise snippet credits external blog | Complete source subtree held pending controlling provenance; Fluent alternative. |
| [Electron Packager](https://github.com/electron/packager/tree/194a24d5cc985e4b9f62270dac9e9aebee5804e6) | 194a24d5cc985e4b9f62270dac9e9aebee5804e6 / 2026-12-23 | [BSD-2-Clause LICENSE](https://github.com/electron/packager/blob/194a24d5cc985e4b9f62270dac9e9aebee5804e6/LICENSE); outside current explicit allowlist | External referral only; no admission. |
| [kurbo](https://github.com/linebender/kurbo/tree/da6747a941c96494e5a4a16962024045da4b5982) | da6747a941c96494e5a4a16962024045da4b5982 / 2026-12-17 | [MIT LICENSE](https://github.com/linebender/kurbo/blob/da6747a941c96494e5a4a16962024045da4b5982/LICENSE-MIT) at dual-license pin; AccessKit comparator | Historical exact derivative pin not asserted; comparator alone, no kurbo source admission. |

## Player experience, asset QA and profiling (2026-12-31)

Exact Git revisions and license files inspected; star counts not re-observed.

| Candidate | Exact revision / date | Verified license and source boundary | Integration / prerequisites |
|---|---|---|---|
| [Godot-Input-Remapping](https://github.com/Maaack/Godot-Input-Remapping/tree/8b7a0ca27af8f96aebc294c942e8f368fc43dd62) | 8b7a0ca27af8f96aebc294c942e8f368fc43dd62 / 2026-12-11 | [MIT LICENSE.txt](https://github.com/Maaack/Godot-Input-Remapping/blob/8b7a0ca27af8f96aebc294c942e8f368fc43dd62/LICENSE.txt); 1 scopes, 44 files | Inert source locks; non-MIT scopes isolated; external dependencies and runtime unqualified. |
| [godot-savekit](https://github.com/fernforestgames/godot-savekit/tree/9ca2dabdfd24712a2ad60b76d0a04e5a981b6e4a) | 9ca2dabdfd24712a2ad60b76d0a04e5a981b6e4a / 2026-06-17 | [MIT LICENSE](https://github.com/fernforestgames/godot-savekit/blob/9ca2dabdfd24712a2ad60b76d0a04e5a981b6e4a/LICENSE); 1 scopes, 27 files | Inert source locks; non-MIT scopes isolated; external dependencies and runtime unqualified. |
| [free-tex-packer-core](https://github.com/odrick/free-tex-packer-core/tree/4db4e8e6bab0c61e5f46052ddd475225d6389918) | 4db4e8e6bab0c61e5f46052ddd475225d6389918 / 2026-11-24 | [MIT LICENSE.md](https://github.com/odrick/free-tex-packer-core/blob/4db4e8e6bab0c61e5f46052ddd475225d6389918/LICENSE.md); 3 scopes, 9 files | Inert source locks; non-MIT scopes isolated; external dependencies and runtime unqualified. |
| [rect_packer](https://github.com/kryptan/rect_packer/tree/4391696bdcf1ac71bd8f5768735233b282edcb02) | 4391696bdcf1ac71bd8f5768735233b282edcb02 / 2017-09-22 | [MIT LICENSE](https://github.com/kryptan/rect_packer/blob/4391696bdcf1ac71bd8f5768735233b282edcb02/LICENSE); 1 scopes, 5 files | Inert source locks; non-MIT scopes isolated; external dependencies and runtime unqualified. |
| [sound](https://github.com/pixijs/sound/tree/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523) | b059b1d23f0a6fa68591989fbc17f9ed7b9a3523 / 2026-12-29 | [MIT LICENSE](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/LICENSE); 4 scopes, 22 files | Inert source locks; non-MIT scopes isolated; external dependencies and runtime unqualified. |
| [yoga](https://github.com/facebook/yoga/tree/62721f25844f01a5a3a62c3b140096aa21223f4f) | 62721f25844f01a5a3a62c3b140096aa21223f4f / 2026-12-30 | [MIT LICENSE](https://github.com/facebook/yoga/blob/62721f25844f01a5a3a62c3b140096aa21223f4f/LICENSE); 1 scopes, 104 files | Inert source locks; non-MIT scopes isolated; external dependencies and runtime unqualified. |
| [glTF-Validator](https://github.com/KhronosGroup/glTF-Validator/tree/40a561dad1bfaee4f1adbcb3d0fb0718fdf6b200) | 40a561dad1bfaee4f1adbcb3d0fb0718fdf6b200 / 2026-11-24 | [Apache-2.0 LICENSE](https://github.com/KhronosGroup/glTF-Validator/blob/40a561dad1bfaee4f1adbcb3d0fb0718fdf6b200/LICENSE); 3 scopes, 43 files | Inert source locks; non-MIT scopes isolated; external dependencies and runtime unqualified. |
| [gltf-asset-auditor](https://github.com/KhronosGroup/gltf-asset-auditor/tree/9d2ffa82e0f8a78292ae4ca7ac404d9b395f5d1c) | 9d2ffa82e0f8a78292ae4ca7ac404d9b395f5d1c / 2026-07-27 | [Apache-2.0 LICENSE](https://github.com/KhronosGroup/gltf-asset-auditor/blob/9d2ffa82e0f8a78292ae4ca7ac404d9b395f5d1c/LICENSE); 1 scopes, 18 files | Inert source locks; non-MIT scopes isolated; external dependencies and runtime unqualified. |
| [tracy](https://github.com/wolfpld/tracy/tree/929fbd318a19dfa67bb975d76d262abfd9203cee) | 929fbd318a19dfa67bb975d76d262abfd9203cee / 2026-12-31 | [BSD-3-Clause LICENSE](https://github.com/wolfpld/tracy/blob/929fbd318a19dfa67bb975d76d262abfd9203cee/LICENSE); 1 scopes, 11 files | Inert source locks; non-MIT scopes isolated; external dependencies and runtime unqualified. |
| [simple-reverb](https://github.com/web-audio-components/simple-reverb/tree/976fe74190e5b6e04bf7acd658b1a54e87bbafa8) | 976fe74190e5b6e04bf7acd658b1a54e87bbafa8 / 2013-02-02 | No standalone controlling LICENSE file found | Credited PixiJS reverb antecedent held. |

## Balance, sequencing, modding, replay, telemetry and asset provenance (2026-12-31)

Exact Git pins and license files inspected where accessible; star counts not re-observed.

| Candidate | Exact revision / date | License / scope | Disposition and prerequisites |
|---|---|---|---|
| [mesa](https://github.com/projectmesa/mesa/tree/cb125b5fee58a77f43525eaa16971ea11ab47fc8) | `cb125b5fee58a77f43525eaa16971ea11ab47fc8` / 2026-12-31 | [Apache-2.0 LICENSE](https://github.com/projectmesa/mesa/blob/cb125b5fee58a77f43525eaa16971ea11ab47fc8/LICENSE); 2 scope(s), 10 files | Inert source lock; native, Python, Node or Godot dependencies remain outside qualification. |
| [phantom-camera](https://github.com/ramokz/phantom-camera/tree/83f3b1a780460bb484e0732dfede9a1f9f6f1e9f) | `83f3b1a780460bb484e0732dfede9a1f9f6f1e9f` / 2026-12-06 | [MIT LICENSE](https://github.com/ramokz/phantom-camera/blob/83f3b1a780460bb484e0732dfede9a1f9f6f1e9f/LICENSE); 1 scope(s), 19 files | Inert source lock; native, Python, Node or Godot dependencies remain outside qualification. |
| [motion-canvas](https://github.com/motion-canvas/motion-canvas/tree/7b91435c301d530351dcf5ebb91dd139c002e405) | `7b91435c301d530351dcf5ebb91dd139c002e405` / 2026-07-02 | [MIT LICENSE](https://github.com/motion-canvas/motion-canvas/blob/7b91435c301d530351dcf5ebb91dd139c002e405/LICENSE); 2 scope(s), 27 files | Inert source lock; native, Python, Node or Godot dependencies remain outside qualification. |
| [tween.js](https://github.com/tweenjs/tween.js/tree/eb07dd2012862269e652129230a71baa4d3608ae) | `eb07dd2012862269e652129230a71baa4d3608ae` / 2024-07-25 | [MIT LICENSE](https://github.com/tweenjs/tween.js/blob/eb07dd2012862269e652129230a71baa4d3608ae/LICENSE); 1 scope(s), 11 files | Inert source lock; native, Python, Node or Godot dependencies remain outside qualification. |
| [godot-demo-recorder](https://github.com/jfmherokiller/godot-demo-recorder/tree/e2a342167bdf783df47413f49b0c05707df20c40) | `e2a342167bdf783df47413f49b0c05707df20c40` / 2026-10-25 | [MIT LICENSE](https://github.com/jfmherokiller/godot-demo-recorder/blob/e2a342167bdf783df47413f49b0c05707df20c40/LICENSE); 1 scope(s), 19 files | Inert source lock; native, Python, Node or Godot dependencies remain outside qualification. |
| [opentelemetry-js](https://github.com/open-telemetry/opentelemetry-js/tree/a1964c49a33c94bad4b89a8639a805c1a8849e7f) | `a1964c49a33c94bad4b89a8639a805c1a8849e7f` / 2026-12-22 | [Apache-2.0 LICENSE](https://github.com/open-telemetry/opentelemetry-js/blob/a1964c49a33c94bad4b89a8639a805c1a8849e7f/LICENSE); 2 scope(s), 30 files | Inert source lock; native, Python, Node or Godot dependencies remain outside qualification. |
| [c2pa-rs](https://github.com/contentauth/c2pa-rs/tree/f7f8d6884f09ce95b4a0fccf617463d7d5b639c5) | `f7f8d6884f09ce95b4a0fccf617463d7d5b639c5` / 2026-12-23 | [Apache-2.0 LICENSE-APACHE](https://github.com/contentauth/c2pa-rs/blob/f7f8d6884f09ce95b4a0fccf617463d7d5b639c5/LICENSE-APACHE); 1 scope(s), 5 files | Inert source lock; native, Python, Node or Godot dependencies remain outside qualification. |
| [MonoMod](https://github.com/MonoMod/MonoMod/tree/c2060542a3b8034f4f7492fca2df7cbe90a0eba7) | `c2060542a3b8034f4f7492fca2df7cbe90a0eba7` / 2026-12-25 | [MIT LICENSE](https://github.com/MonoMod/MonoMod/blob/c2060542a3b8034f4f7492fca2df7cbe90a0eba7/LICENSE); 1 scope(s), 3 files | Inert source lock; native, Python, Node or Godot dependencies remain outside qualification. |
| [tween.js](https://github.com/tweenjs/tween.js/tree/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba) | `09f2a635d7021d4f0c6be50a182ebc5be79ee2ba` / 2026-11-17 | [MIT LICENSE](https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/LICENSE) | **Held:** Latest source credits Three.js-derived Curve.ts; exact derivative attribution not fully reconciled. v25.0.0 separately admitted. |
| [godot-mod-loader](https://github.com/GodotModding/godot-mod-loader/tree/2fbf7b0671aec9e1999617055e40c275214d3ae9) | `2fbf7b0671aec9e1999617055e40c275214d3ae9` / 2026-08-21 | [CC0-1.0 LICENSE](https://github.com/GodotModding/godot-mod-loader/blob/2fbf7b0671aec9e1999617055e40c275214d3ae9/LICENSE) | **Held:** Root and addon CC0 grant outside authorized allowlist; external route only. |
| [Harmony](https://github.com/pardeike/Harmony/tree/77d29f71fcc6196027879702b83e9449224ffc1a) | `77d29f71fcc6196027879702b83e9449224ffc1a` / 2026-11-18 | [MIT LICENSE](https://github.com/pardeike/Harmony/blob/77d29f71fcc6196027879702b83e9449224ffc1a/LICENSE) | **Held:** Exact CRLF license cannot pass existing byte-exact LF notice audit; no normalization or admission. |
| [HarmonyX](https://github.com/BepInEx/HarmonyX/tree/217cc408cc3909ee67c727a2d782bede84f6c2b1) | `217cc408cc3909ee67c727a2d782bede84f6c2b1` / 2026-07-08 | [MIT LICENSE](https://github.com/BepInEx/HarmonyX/blob/217cc408cc3909ee67c727a2d782bede84f6c2b1/LICENSE) | **Held:** Root and inherited Harmony grants are CRLF; exact notice audit and derivative Patch.cs provenance held. |
| [godot-replayer-system](https://github.com/drsounds/godot-replayer-system/tree/8668e027a075d45985fb18398690085627f4c348) | `8668e027a075d45985fb18398690085627f4c348` / 2022-09-25 | [MIT LICENSE](https://github.com/drsounds/godot-replayer-system/blob/8668e027a075d45985fb18398690085627f4c348/LICENSE) | **Held:** Complete addon directory contains binary icon/art assets and no smaller source-only tree; Godot 3.5 older alternative held. |
| [modio-sdk](https://github.com/modio/modio-sdk/tree/0b5aa1cefa1a9751b2e39e5351276d39466a1499) | `0b5aa1cefa1a9751b2e39e5351276d39466a1499` / 2026-12-01 | [MIT LICENSE](https://github.com/modio/modio-sdk/blob/0b5aa1cefa1a9751b2e39e5351276d39466a1499/LICENSE) | **Held:** Core entities include external rating methodology reference; full SDK dependencies and independently governed hosted service not admitted. |
| [godot-rollback-netcode](https://github.com/SnopekGames/godot-rollback-netcode) | Unverified | Repository clone not accessible; no verified license | No admission. |

## Animation, branching narrative, terrain, destruction and benchmarking (2026-12-31)

Exact Git pins and license files inspected, including per-file grants where distinct; star counts not re-observed.

| Candidate | Exact revision / date | License / scope | Disposition and prerequisites |
|---|---|---|---|
| [reverse-animate-anything](https://github.com/GameFXAI/reverse-animate-anything/tree/5aeda9f079b69ca29a35e393e7db809dea974b2b) | `5aeda9f079b69ca29a35e393e7db809dea974b2b` / 2026-12-17 | [MIT LICENSE](https://github.com/GameFXAI/reverse-animate-anything/blob/5aeda9f079b69ca29a35e393e7db809dea974b2b/LICENSE); 1 scope(s), 11 files | Inert source lock; Node, .NET, Godot or native C++ dependencies remain outside qualification. |
| [YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner/tree/be40c83ca03812590194fde354d216a44311c0c9) | `be40c83ca03812590194fde354d216a44311c0c9` / 2026-12-23 | [MIT LICENSE.md](https://github.com/YarnSpinnerTool/YarnSpinner/blob/be40c83ca03812590194fde354d216a44311c0c9/LICENSE.md); 5 scope(s), 34 files | Inert source lock; Node, .NET, Godot or native C++ dependencies remain outside qualification. |
| [Terrain3D](https://github.com/TokisanGames/Terrain3D/tree/2d1bf6272afee3fc11f05051eb8289544d6cf922) | `2d1bf6272afee3fc11f05051eb8289544d6cf922` / 2026-12-28 | [MIT LICENSE.txt](https://github.com/TokisanGames/Terrain3D/blob/2d1bf6272afee3fc11f05051eb8289544d6cf922/LICENSE.txt); 2 scope(s), 9 files | Inert source lock; Node, .NET, Godot or native C++ dependencies remain outside qualification. |
| [godot_voxel](https://github.com/Zylann/godot_voxel/tree/6e520932e288a6e255eca977fb2a580351f0acf3) | `6e520932e288a6e255eca977fb2a580351f0acf3` / 2026-12-28 | [MIT LICENSE.md](https://github.com/Zylann/godot_voxel/blob/6e520932e288a6e255eca977fb2a580351f0acf3/LICENSE.md); 2 scope(s), 21 files | Inert source lock; Node, .NET, Godot or native C++ dependencies remain outside qualification. |
| [Blast](https://github.com/NVIDIAGameWorks/Blast/tree/636e7eb43b8d41e44c40eb1b4799bfd027f17ba7) | `636e7eb43b8d41e44c40eb1b4799bfd027f17ba7` / 2026-09-28 | [BSD-3-Clause PACKAGE-LICENSES/blast-sdk-LICENSE.md](https://github.com/NVIDIAGameWorks/Blast/blob/636e7eb43b8d41e44c40eb1b4799bfd027f17ba7/PACKAGE-LICENSES/blast-sdk-LICENSE.md); 3 scope(s), 20 files | Inert source lock; Node, .NET, Godot or native C++ dependencies remain outside qualification. |
| [benchmark](https://github.com/google/benchmark/tree/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc) | `44fe2bc08fd94dc07c531b8aa8c839e49f1314fc` / 2026-12-22 | [Apache-2.0 LICENSE](https://github.com/google/benchmark/blob/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc/LICENSE); 2 scope(s), 25 files | Inert source lock; Node, .NET, Godot or native C++ dependencies remain outside qualification. |
| [UniVRM](https://github.com/vrm-c/UniVRM/tree/0c9d3359e661af860938ec250eec79a0ac92df46) | `0c9d3359e661af860938ec250eec79a0ac92df46` / 2026-12-09 | [MIT LICENSE.txt](https://github.com/vrm-c/UniVRM/blob/0c9d3359e661af860938ec250eec79a0ac92df46/LICENSE.txt) | **Held:** CRLF grant cannot pass existing byte-exact LF notice verification; downstream packages and Unity runtime held. |
| [THREE.IK](https://github.com/jsantell/THREE.IK/tree/cdd3650247ca32155a5667a01e729a7ce38de1c4) | `cdd3650247ca32155a5667a01e729a7ce38de1c4` / 2021-10-27 | [MIT LICENSE](https://github.com/jsantell/THREE.IK/blob/cdd3650247ca32155a5667a01e729a7ce38de1c4/LICENSE) | **Held:** Complete source includes Unity TransformPoint and pinned Babylon.js code attribution requiring independent clearance; GameFXAI retargeting/IK source is separately qualified. |
| [nanobench](https://github.com/martinus/nanobench/tree/d01770493c9a1df6a3cd7134c6e753ae5b228c68) | `d01770493c9a1df6a3cd7134c6e753ae5b228c68` / 2026-12-15 | [MIT LICENSE](https://github.com/martinus/nanobench/blob/d01770493c9a1df6a3cd7134c6e753ae5b228c68/LICENSE) | **Held:** Single-header implementation credits Google Benchmark compiler barriers, ROMU PRNG and other external algorithm sources; complete scope held. |

## Facial motion, navigation, environment, spatial audio and texture tooling (2026-12-31)

Exact Git pins and controlling grants inspected; star counts not re-observed.

| Candidate | Exact revision / date | License / scope | Disposition and prerequisites |
|---|---|---|---|
| [three-vrm](https://github.com/pixiv/three-vrm/tree/d381848d37a6342b9e4b0c1dc94a91e0d0b95648) | `d381848d37a6342b9e4b0c1dc94a91e0d0b95648` / 2026-12-22 | [MIT LICENSE](https://github.com/pixiv/three-vrm/blob/d381848d37a6342b9e4b0c1dc94a91e0d0b95648/LICENSE); 2 scope(s), 33 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [rhubarb-lip-sync](https://github.com/DanielSWolf/rhubarb-lip-sync/tree/db4fcbfa0c515ffff42148a5cce66cb5ab16e96e) | `db4fcbfa0c515ffff42148a5cce66cb5ab16e96e` / 2026-12-30 | [MIT LICENSE.md](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/db4fcbfa0c515ffff42148a5cce66cb5ab16e96e/LICENSE.md); 3 scope(s), 35 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [recast-navigation-js](https://github.com/isaac-mason/recast-navigation-js/tree/8a2ece9f8b4947fcb328e17c7ac76c41744021b3) | `8a2ece9f8b4947fcb328e17c7ac76c41744021b3` / 2026-10-30 | [MIT LICENSE](https://github.com/isaac-mason/recast-navigation-js/blob/8a2ece9f8b4947fcb328e17c7ac76c41744021b3/LICENSE); 3 scope(s), 35 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [RVO2](https://github.com/snape/RVO2/tree/9f741bbed308086f835abc9c3d44c612798a9962) | `9f741bbed308086f835abc9c3d44c612798a9962` / 2026-12-21 | [Apache-2.0 LICENSE](https://github.com/snape/RVO2/blob/9f741bbed308086f835abc9c3d44c612798a9962/LICENSE); 1 scope(s), 16 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [TCA_Weather_System](https://github.com/kS222138/TCA_Weather_System/tree/42e9d4f5d56c1103a75071cf5e83dadf414fd4a8) | `42e9d4f5d56c1103a75071cf5e83dadf414fd4a8` / 2026-04-24 | [MIT LICENSE](https://github.com/kS222138/TCA_Weather_System/blob/42e9d4f5d56c1103a75071cf5e83dadf414fd4a8/LICENSE); 4 scope(s), 52 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [resonance-audio](https://github.com/resonance-audio/resonance-audio/tree/4556a46afd4ffae092aa281bfd072eb0279d3a29) | `4556a46afd4ffae092aa281bfd072eb0279d3a29` / 2022-09-08 | [Apache-2.0 LICENSE](https://github.com/resonance-audio/resonance-audio/blob/4556a46afd4ffae092aa281bfd072eb0279d3a29/LICENSE); 3 scope(s), 54 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [jfxr](https://github.com/ttencate/jfxr/tree/e971e4c183beddaff3abcebb77f2eaae17a2b83b) | `e971e4c183beddaff3abcebb77f2eaae17a2b83b` / 2026-07-08 | [BSD-3-Clause lib/LICENSE](https://github.com/ttencate/jfxr/blob/e971e4c183beddaff3abcebb77f2eaae17a2b83b/lib/LICENSE); 1 scope(s), 4 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [DirectXTex](https://github.com/microsoft/DirectXTex/tree/297b7979cc797f846720f7064fa36e15b77c87aa) | `297b7979cc797f846720f7064fa36e15b77c87aa` / 2026-12-29 | [MIT LICENSE](https://github.com/microsoft/DirectXTex/blob/297b7979cc797f846720f7064fa36e15b77c87aa/LICENSE); 2 scope(s), 12 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [basis_universal](https://github.com/BinomialLLC/basis_universal/tree/6f430afa7d14bba201e13d130c47b7c14d9c23ae) | `6f430afa7d14bba201e13d130c47b7c14d9c23ae` / 2026-12-31 | [Apache-2.0 LICENSE](https://github.com/BinomialLLC/basis_universal/blob/6f430afa7d14bba201e13d130c47b7c14d9c23ae/LICENSE); 2 scope(s), 11 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [filament](https://github.com/google/filament/tree/a4914a5070904c74e0aab13a362794c17785d307) | `a4914a5070904c74e0aab13a362794c17785d307` / 2026-12-31 | [Apache-2.0 LICENSE](https://github.com/google/filament/blob/a4914a5070904c74e0aab13a362794c17785d307/LICENSE); 4 scope(s), 15 files | Inert source lock; external model, asset, native, browser or engine dependencies not admitted. |
| [TalkingHead](https://github.com/met4citizen/TalkingHead/tree/7dfb8c08d76ade04d399c9f93347d606cfa426f1) | `7dfb8c08d76ade04d399c9f93347d606cfa426f1` / 2026-12-20 | [MIT LICENSE](https://github.com/met4citizen/TalkingHead/blob/7dfb8c08d76ade04d399c9f93347d606cfa426f1/LICENSE) | **Held:** Complete module tree includes externally attributed viseme rules and Three.js CCD IK adaptation; avatars, clips, fonts and audio excluded. |
| [Sky3D](https://github.com/TokisanGames/Sky3D/tree/6924a09043b021814f96e0e98b63fe4012c7fe59) | `6924a09043b021814f96e0e98b63fe4012c7fe59` / 2026-12-19 | [MIT LICENSE.txt](https://github.com/TokisanGames/Sky3D/blob/6924a09043b021814f96e0e98b63fe4012c7fe59/LICENSE.txt) | **Held:** Astronomical/light-scattering source and sky shader contain outside algorithm/code references; assets separately licensed. |
| [ZzFX](https://github.com/KilledByAPixel/ZzFX/tree/7e0cd48da2c1cb6b16b4a7ad7e87bf3f0cf321b8) | `7e0cd48da2c1cb6b16b4a7ad7e87bf3f0cf321b8` / 2026-12-18 | [MIT LICENSE](https://github.com/KilledByAPixel/ZzFX/blob/7e0cd48da2c1cb6b16b4a7ad7e87bf3f0cf321b8/LICENSE) | **Held:** Root source files coexist with media and no smaller source-only directory; held under complete-MIT-tree policy. |
| [jsfxr](https://github.com/chr15m/jsfxr/tree/b7b6aa27d62f8f356db267276bf54b451555c49d) | `b7b6aa27d62f8f356db267276bf54b451555c49d` / 2026-05-05 | [Unlicense UNLICENSE](https://github.com/chr15m/jsfxr/blob/b7b6aa27d62f8f356db267276bf54b451555c49d/UNLICENSE) | **Held:** Outside allowlist; separate referral only. |
| [postprocessing](https://github.com/pmndrs/postprocessing/tree/e51bb4eb878c6122a42011309c5c5d7dd1fd7ee0) | `e51bb4eb878c6122a42011309c5c5d7dd1fd7ee0` / 2026-12-31 | [Zlib LICENSE.md](https://github.com/pmndrs/postprocessing/blob/e51bb4eb878c6122a42011309c5c5d7dd1fd7ee0/LICENSE.md) | **Held:** Outside allowlist; external referral only. |
| [FidelityFX-CACAO](https://github.com/GPUOpen-Effects/FidelityFX-CACAO/tree/0ddca95e6714727a252ead345591ca8f2598f261) | `0ddca95e6714727a252ead345591ca8f2598f261` / 2021-04-23 | [MIT license.txt](https://github.com/GPUOpen-Effects/FidelityFX-CACAO/blob/0ddca95e6714727a252ead345591ca8f2598f261/license.txt) | **Held:** Non-UTF-8 source header bytes and Intel antecedent notices require exact attribution handling; no source admitted. |
| [xatlas](https://github.com/jpcy/xatlas/tree/f700c7790aaa030e794b52ba7791a05c085faf0c) | `f700c7790aaa030e794b52ba7791a05c085faf0c` / 2022-07-26 | [MIT LICENSE](https://github.com/jpcy/xatlas/blob/f700c7790aaa030e794b52ba7791a05c085faf0c/LICENSE) | **Held:** Previously held UV unwrapping attribution remains unresolved at identical pin; no admission. |
| [aobaker](https://github.com/prideout/aobaker/tree/e4bcfd0916c2432441b32a4644864c20401f76db) | `e4bcfd0916c2432441b32a4644864c20401f76db` / 2019-04-23 | No controlling root LICENSE located | **Held:** AO texture baker source and bundled dependencies unqualified. |
| [tuxalin/atmosphere](https://github.com/tuxalin/atmosphere) | Unverified | Clone unavailable; no verified grant | No admission. |
| [jfxr/jfxr](https://github.com/jfxr/jfxr) | Unverified | Clone unavailable; no verified grant | Correct candidate ttencate/jfxr qualified in part. |

## North Star capability audit follow-up (2026-12-31)

Star counts not re-observed. Source-only references, no runtime enabled.

| Candidate / exact pin | License | Scope / prerequisite for future runtime |
|---|---|---|
| [harmony-public-patching-source](https://github.com/pardeike/Harmony/tree/77d29f71fcc6196027879702b83e9449224ffc1a) (2026-11-18) | MIT, exact notices preserved | Harmony/Public (15 files); upstream dependencies and host independently reviewed before execution. |
| [harmonyx-patching-interface-source](https://github.com/BepInEx/HarmonyX/tree/217cc408cc3909ee67c727a2d782bede84f6c2b1) (2026-07-08) | MIT, exact notices preserved | Harmony/Public/Patching (5 files); upstream dependencies and host independently reviewed before execution. |
| [univrm-runtime-control-rig](https://github.com/vrm-c/UniVRM/tree/0c9d3359e661af860938ec250eec79a0ac92df46) (2026-12-09) | MIT, exact notices preserved | Packages/VRM10/Runtime/Components/Vrm10Runtime/ControlRig (6 files); upstream dependencies and host independently reviewed before execution. |
| [phantom-camera-core-source](https://github.com/ramokz/phantom-camera/tree/83f3b1a780460bb484e0732dfede9a1f9f6f1e9f) (2026-12-06) | MIT, exact notices preserved | addons/phantom_camera/scripts/phantom_camera (23 files); upstream dependencies and host independently reviewed before execution. |
| [phantom-camera-host-source](https://github.com/ramokz/phantom-camera/tree/83f3b1a780460bb484e0732dfede9a1f9f6f1e9f) (2026-12-06) | MIT, exact notices preserved | addons/phantom_camera/scripts/phantom_camera_host (4 files); upstream dependencies and host independently reviewed before execution. |
| [phantom-camera-managers-source](https://github.com/ramokz/phantom-camera/tree/83f3b1a780460bb484e0732dfede9a1f9f6f1e9f) (2026-12-06) | MIT, exact notices preserved | addons/phantom_camera/scripts/managers (4 files); upstream dependencies and host independently reviewed before execution. |
| [tonejs-oscillator-source](https://github.com/Tonejs/Tone.js/tree/bdec0320f6ce0b805e90c40d8ff3bf3c6b4032e4) (2026-12-31) | MIT, exact notices preserved | Tone/source/oscillator (19 files); upstream dependencies and host independently reviewed before execution. |
| [tonejs-envelope-source](https://github.com/Tonejs/Tone.js/tree/bdec0320f6ce0b805e90c40d8ff3bf3c6b4032e4) (2026-12-31) | MIT, exact notices preserved | Tone/component/envelope (6 files); upstream dependencies and host independently reviewed before execution. |
| [Godot historical comparator](https://github.com/godotengine/godot/tree/51991e20143a39e9ef0107163eaf283ca0a761ea) | MIT LICENSE.txt and camera file header | Attribution reference only; no engine source admission. |
| [PolyBake](https://github.com/metarex21/PolyBake/tree/7336c32216efb5e171825a9db991bb84fc4dbee4) (2026-01-07) | MIT exact root LICENSE | Held: standalone root Python source alongside archive; no complete bounded subtree admitted under existing policy. Blender external prerequisite. |

See [complete registry crosswalk](docs/CAPABILITY_COVERAGE.md).

## Targeted reproducible workflow and mesh-map alternatives (2026-12-31)

Exact upstream pins/license files inspected; stars not re-observed.

| Candidate / exact pin and date | License | Disposition / prerequisite |
|---|---|---|
| [texturecraft-mesh-map-source](https://github.com/thepixopik/texturecraft/tree/9608a4cbe4c87ed0b47a45bce414396a52cf696c) (2026-11-17) | MIT | crates/bake/src/map (16 files); source-only; reviewed external dependencies and native host required for any later execution. |
| [texturecraft-cage-source](https://github.com/thepixopik/texturecraft/tree/9608a4cbe4c87ed0b47a45bce414396a52cf696c) (2026-11-17) | MIT | crates/bake/src/cage (5 files); source-only; reviewed external dependencies and native host required for any later execution. |
| [texturecraft-ray-tracing-source](https://github.com/thepixopik/texturecraft/tree/9608a4cbe4c87ed0b47a45bce414396a52cf696c) (2026-11-17) | MIT | crates/bake/src/tracing (9 files); source-only; reviewed external dependencies and native host required for any later execution. |
| [in-toto-attestation-models-source](https://github.com/in-toto/in-toto/tree/e352b43ad7cb8915d84c36d791aa61346152a0a3) (2026-08-27) | Apache-2.0 | in_toto/models (6 files); source-only; reviewed external dependencies and native host required for any later execution. |
| [UVAtlas](https://github.com/microsoft/UVAtlas/tree/3a7eaedb26dec6c1a5b5321692b6da2a6902cd4c) (2026-04-22) | Exact MIT LICENSE | Archived; isochart attribution unresolved, reference only. |
| [DirectXMesh](https://github.com/microsoft/DirectXMesh/tree/e7265b13be07af36f1d2bbf5e3260ac9b610bb62) (2026-12-16) | Exact MIT LICENSE | Mesh cleanup/normal/tangent/optimization useful; cache optimization attribution and full scope review pending. |
| [Material Painter](https://github.com/alla2001/material-painter/tree/f176e6c7d86779d0f944482c11346d772a2291b3) (2026-11-18) | Exact GPL-3.0 LICENSE | Rejected from bundling; independently licensed external route only. |

## UV, material, retarget, replay and packaging follow-up (2026-12-31)

Stars not re-observed; exact source pins and grants inspected on admitted scopes.

| Candidate / exact pin and date | License | Scope / prerequisite |
|---|---|---|
| [openabf-uv-parameterization-source](https://github.com/educelab/OpenABF/tree/6a314139fd48d1c13a90baa200ebd706e014b31c) (2026-12-03) | Apache-2.0 | include/OpenABF (20 files); inert source, separately reviewed external dependencies prerequisite. |
| [texturecraft-bake-settings-source](https://github.com/thepixopik/texturecraft/tree/9608a4cbe4c87ed0b47a45bce414396a52cf696c) (2026-11-17) | MIT | crates/core/src/bake (37 files); inert source, separately reviewed external dependencies prerequisite. |
| [netfox-property-snapshot-source](https://github.com/foxssake/netfox/tree/339830e360bb7bda1c5ff4641471f2b91bc690b0) (2026-12-11) | MIT | addons/netfox/properties (9 files); inert source, separately reviewed external dependencies prerequisite. |
| [netfox-rollback-source](https://github.com/foxssake/netfox/tree/339830e360bb7bda1c5ff4641471f2b91bc690b0) (2026-12-11) | MIT | addons/netfox/rollback (7 files); inert source, separately reviewed external dependencies prerequisite. |
| [node-archiver-packaging-source](https://github.com/archiverjs/node-archiver/tree/52d1d349dfa2bf17956ecab56f477736688a9c5e) (2026-05-08) | MIT | lib (6 files); inert source, separately reviewed external dependencies prerequisite. |
| [three-vrm humanoid](https://github.com/pixiv/three-vrm/tree/d381848d37a6342b9e4b0c1dc94a91e0d0b95648/packages/three-vrm-core/src/humanoid) | MIT root; cited VRM spec grant not recovered at 94e82dd346fa6cf0337c4421728640e5252dd38e | Held 16-file full subtree, no humanoid runtime. |
| [three-ws-retarget](https://github.com/nirholas/three-ws-retarget/tree/98a93b0b223d5a8d7e71422bf87002be056af0d5) (2026-12-12) | Exact Apache-2.0 LICENSE | Only source public entry references absent monorepo implementation; held. |
| [repro-zipfile](https://github.com/drivendataorg/repro-zipfile/tree/b9345becaf8750216338bb793e1d13902c5834c6) (2026-12-02) | Exact MIT plus PSF-2.0 LICENSE | Out-of-allowlist code; external referral only. |
| [Godot Replayer](https://github.com/drsounds/godot-replayer-system/tree/8668e027a075d45985fb18398690085627f4c348) (2022-09-25) | Exact MIT LICENSE, scripts contain MIT headers | Mixed artwork subtree, still held. |
| [rigorous](https://github.com/douglaslassance/rigorous), [Godot Rollback Netcode](https://github.com/snopek-games/godot-rollback-netcode) | Unverified: clone unavailable | No admission. |

## North Star remaining capability gaps (2026-12-31)

| Candidate / exact pin | License | Scope / prerequisite |
|---|---|---|
| [godot-benchmarks-physics-source](https://github.com/godotengine/godot-benchmarks/tree/ff8e67af1eac6054f011ee7137163b64bd0bf7fb) (2026-11-12) | MIT | benchmarks/physics (20 files); inert reference only; Engine-specific 2D/3D physics workloads for collision areas, raycasts, rigid bodies, character bodies and triangle meshes; external fixture scenes excluded. |
| [godot-benchmarks-navigation-source](https://github.com/godotengine/godot-benchmarks/tree/ff8e67af1eac6054f011ee7137163b64bd0bf7fb) (2026-11-12) | MIT | benchmarks/navigation (12 files); inert reference only; Engine-specific AStar and navigation agent workloads; external supplemental scenes, navmeshes and icons excluded. |
| [gwj-accessible-options-source](https://github.com/GodotWildJam/gwj-accessibility-scripts/tree/2d530660167af47b3fd85ec9097ac80d292c4010) (2026-12-08) | MIT | addons/gwj_accessibility_scripts/options (14 files); inert reference only; Config-backed settings, audio mute and volume controls, single-action rebinding and reusable UI scenes; no plugin or artwork. |
| [GodotInputRecorder](https://github.com/bitwes/GodotInputRecorder/tree/c86544f0b4c8efbbd5bc80572265c36eef793546) | Not established | Held; no controlling LICENSE found, no runtime or asset admission. |
| [Godot Input Helper](https://github.com/nathanhoad/godot_input_helper/tree/f2ea55d5a770478d397a91eea6c7851d7c331ebc) | MIT root and addon | Mixed artwork, editor update/download code and overlapping remapping scope; held. |
| [godot-ci](https://github.com/abarichello/godot-ci/tree/22a1d65c9eeb61b560cf3b1782a0c8d553d54333) | MIT root | Build/publish container and actions require separately authorized downloads/credentials and no distinct bounded source subtree identified; reference only. |


## Character production research leads

January 1, 2027 — gap-driven leads, not newly admitted source scopes or executed tools. Exact release/rights, dependency, local resource, security, cost and output/export qualification remain separate. Existing pins, license holds and count totals are unchanged.

| Lead / existing route | Differentiated question | Disposition / next evidence |
|---|---|---|
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2), existing GameFactory-3A object generation routes | Can a general textured mesh be retopologized into a valid expression-ready original character? | Existing scoped source only; no model/runtime promotion. Check GPU prerequisites at the exact pin and evaluate identity/functional mouth and eyes, not just GLB import. |
| [GameFactory-3A motion](https://github.com/OpenDCAI/GameFactory-3A), [Reverse Animate Anything](https://github.com/GameFXAI/reverse-animate-anything) | Can original motion be retargeted with physically credible rig and cloth deformation? | Existing scoped sources only; no automatic motion capture, skinning or facial animation acceptance. Maintain current held sources. |
| [Blender](https://www.blender.org/), existing Blender skills, TextureCraft, OpenABF | Can an independently cleared garment be fitted with realistic layered geometry, materials and reproducible skin weights? | Existing separate authoring/diagnostic routes; apply original or independently cleared garment fixture when authorized. |
| [MetaHuman](https://www.metahuman.com/), [Headshot](https://www.reallusion.com/character-creator/headshot/) | Does specialized topology materially improve realistic character identity and expression-ready anatomy over generic generation? | Official external research leads only. Proprietary/runtime terms, account/cloud, export, cost and portable output unqualified. No bundled code or asset; not a universal preference. |
| [NVIDIA Audio2Face-3D](https://github.com/NVIDIA/Audio2Face-3D), existing Rhubarb/Three-VRM and Kokoro/Sonic Rift references | Can expressive facial performance be synchronized to the intended authorized voice with stable interaction and interruption? | Audio2Face external research lead, other existing scope/adapter dispositions unchanged. Verify exact weights, runtime rights and dependencies independently. |
| [Fab](https://www.fab.com/), other legitimate independently cleared asset libraries | Can ready-made apparel and motion satisfy project quality, format, cost and license constraints before authoring from scratch? | Asset discovery only. No asset or catalogue runtime admission; check per-listing terms and free/paid status; prioritize cost-compliant and permitted assets. |

See [character production](docs/CHARACTER_PRODUCTION.md) for evaluation gates and [capability gaps](docs/CAPABILITY_COVERAGE.md#character-production-capability-gaps). No feature expansion or runtime activity is authorized by these entries.

Follow-up: [zero-cost character tool qualification](docs/CHARACTER_TOOL_QUALIFICATION.md) adds pinned research for FreeSewing, GarmentCode, OpenSew-2, UniRig, SkinTokens and MediaPipe, free garment/material listings, and independently executed native Blender diagnostics. No external source admission or runtime activation.
