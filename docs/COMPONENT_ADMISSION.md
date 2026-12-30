# Component admission register

## Scope freeze

Owner direction: incorporate already-discovered component repositories with verified appropriate licensing; avoid additional functionality, discovery scope, or scope creep. This pass changes component inventory, source Gitlinks, notices and routing restrictions only. No new engine controls, scene-contract operations, adapters, installed packages or enabled MCP endpoints.

The owner instruction was translated into a caller-supplied policy for Qortara Logic: component_admission allowed, feature_expansion forbidden. Hosted policy evaluation returned allow for component_admission and block for feature_expansion. These are policy evaluations over supplied text, not independent evidence or authorization to execute.

## Source admissions

The following MIT repositories are admitted at their historically reviewed source revisions, not at their moving latest branches. Exact controlling LICENSE files were read from the detached checkout, copied verbatim into THIRD_PARTY_NOTICES.md, and registered in manifest.json. Their tracked file inventories and license declarations were screened; no upstream scripts, hooks, agent skills, or engine services were activated.

| Component | Exact pin | Admission |
|---|---|---|
| [Godot Skills](https://github.com/vl4dt/godot-skills/tree/1ae280d35f2cc3931d4d8eb63f4bac82d6acf4a0) | 1ae280d35f2cc3931d4d8eb63f4bac82d6acf4a0 | MIT; 164 tracked files, no nested controlling license or binary/media package found. Inert reference. Prior 6 reference-only / 17 rejected Skillz decisions remain in force; no blanket install, bridge or unsupported API acceptance. |
| [Narrative Skills](https://github.com/bladecoder/narrative-skills/tree/c0948f7970178b72bb9561030372e75d303d37b3) | c0948f7970178b72bb9561030372e75d303d37b3 | MIT; README explicitly licenses the repository and contribution policy requires MIT. 186 tracked files, including repository example manuscript exports, Ink scripts and narrative methods. Reference only; no installer or examples executed. |

## External-only reconciliation

These discovered candidates are incorporated as explicit, pinned manifest entries, **not** bundled source or activated dependencies. Root MIT or Apache-2.0 is not sufficient to clear all included material.

| Candidate | Root license | Exact source or scope finding |
|---|---|---|
| GodSVG | MIT | Noto Sans and JetBrains Mono tracked fonts declare OFL-1.1 in the actual third-party license UI; Droid Sans Apache-2.0. Strict bundling allowlist does not include OFL. |
| Vecto3d | MIT | Included audio, font and texture corpus; individual licenses/provenance not verified. |
| Chatterbox | MIT | Numerous Apache-2.0 source headers and external FunASR/3D-Speaker provenance; runtime/model/voice rights not fully cleared. |
| TRELLIS.2 | MIT | Included HDRIs expressly CC0; other example images, archives and native dependencies remain independent. |
| Resource2Skill | MIT | Extensive media, generated skills and third-party runtime; all individual rights and execution authority not cleared. |
| j4flmao agent-skills | MIT | Broad multi-domain source collection; historical game/Web3D subset is reference-only. Whole collection not needed for the bounded game workflow. |
| Media Production Skills | MIT | Credits describe adapted algorithms and restricted-source ideas; derivative notice audit and destructive method review pending. |
| DCC Buddy Blender | MIT | Media/fixture provenance, dependency and bridge security not cleared. |
| Agent Game Forge | Apache-2.0 | Exact source LICENSE verified; separate IDE, only external reference under existing scope. |
| DCC Buddy core | MIT | Exact 0.22.2 source and license verified; negative peer-authentication test, published packages and transitive rights not cleared. |
| Bevy engine | MIT OR Apache-2.0 | Exact dual source licenses verified; external runtime and examples, no engine code/assets bundled. |

Earlier external-only entries remain in the manifest: CoplayDev Unity MCP (nested Unity terms), UE Audio MCP (GPL vendor source), Sculta (prebuilt binary and assets), Ludo CLI (CC0 and ambiguous fixtures), Pixelorama (asset terms), Kokoro (Apache-2.0 and model/voice terms), Unity Agent Client (DLL provenance), DCC Buddy Unity/Unreal (media, dependent core/security), Epic official Unreal MCP (proprietary runtime), and the separately installed Apache-2.0 gamedev router. NightVibes UnrealMCP is rejected for no controlling license; GPL/AGPL sources stay out-of-tree. Discovery lists are research references, not installed components.

The [manifest](../manifest.json) contains source URLs, exact pins where verified, license hashes newly captured in this pass and admission dispositions. The [research matrix](../RESEARCH_MATRIX.md) preserves the wider discovery history and original metrics. No unqualified editor activation or feature development is implied by this component inventory.


## Final admission follow-up

Source admission is distinct from activating or bundling an installed runtime. The exact historical j4flmao source tree has 4,808 tracked text/configuration files, a single MIT controlling license, no vendored binary/media packages, no nested Gitlinks, and no flagged denylisted license declaration. It is now pinned under `external/game-web3d-skills` at `982203e52afe0b726a7847599a8bfb293890e0c5`. Only historically reviewed game/Web3D methods remain eligible for consultation; no automatic installer, hooks, or unrelated-domain activation.

Agent Game Forge at `96c8e15e450fc6fa4c96c60d1ddef41b0df43276` is a separate, explicitly Apache-2.0 licensed source reference at `isolated/agent-game-forge`. The 239 tracked files include project branding and screenshots identified as its own application in README, no nested license files, Gitlinks, vendored binary packages or separately identified third-party media. The upstream README expressly permits use, modification, forking and distribution under Apache-2.0. Exact LICENSE is preserved in the notices; there is no tracked NOTICE at this pin. Its package dependencies, runtime, generated games, assets and services remain external and unqualified. The root MIT license does not cover the isolated source. The audit rejects non-MIT in `external/`, requires isolated Apache/BSD source to be inert with no MCP binding and checks all Gitlinks. No runtime or feature change.

Additional confirmed hold evidence:

- Pixelorama: `installer/utils/LICENSE` is GPL-3.0; `addons/aimg_io/COPYING.txt` is a public-domain dedication and `addons/dockable_container/LICENSE` is CC0. External binary only.
- Awesome gamedev agent skills: Apache-2.0 root and author NOTICE inspected, but six tracked website fonts and sponsor artwork lack individually verified license texts. External-only.
- DCC Buddy core: tracked application icons identify third-party DCC products, and exact media rights remain unresolved as well as the authenticated-peer blocker.
- Media production skills: exact MIT root and author credits inspected again. Adapted algorithms credited to other repositories without exact revision/license provenance; no whole-tree admission.
- Chatterbox: Apache-2.0 headers and a third-party MIT adaptation referencing an absent included license directory; no complete derivative notice clearance.

These are source admission decisions only. No new capabilities, models, assets, engine controls or package installs were introduced.

## Focused licensing blocker resolution (2026-12-29)

No additional feature work, runtime installation or new MCP routes. The two admitted historical releases are independent source references; newer candidate pins and their separate runtime/security hold remain in the manifest.

| Source | Exact release pin | Source admission evidence |
|---|---|---|
| [DCC Buddy Blender v0.1.25](https://github.com/dcc-mcp/dcc-mcp-blender/tree/11c2e462f31ad8b4a9ec5aaaba5e3aa05f4e5ef9) | `11c2e462f31ad8b4a9ec5aaaba5e3aa05f4e5ef9` | 451 tracked files, exact MIT LICENSE, no media or binary packages, nested controlling licenses, symlinks, or Gitlinks; source/declaration scan found no denylisted license. Real Blender tool and skill source, not a placeholder. |
| [DCC Buddy Core v0.10.0](https://github.com/dcc-mcp/dcc-mcp-core/tree/adabad4fb64d983d52b4f148147497351354633d) | `adabad4fb64d983d52b4f148147497351354633d` | 114 tracked files, exact MIT LICENSE, no media or binary packages, nested controlling licenses, symlinks, or Gitlinks; source/declaration scan found no denylisted license. Foundational action and protocol source. |

These are the latest **media-free release tags** found in each upstream history, not current runtime releases. Blender v0.1.25 declares core >=0.19.17,<1.0.0, so the admitted Core v0.10.0 is **not** a compatible dependency. Neither source reference may be executed or loaded as an editor addon. No source admission is a claim about any published wheel, transitive dependency, or the previously failed peer-authentication test.

Remaining exact boundaries:

- **Sculta:** current source root and fastlibjpeg licenses are MIT. `bench/README.md` identifies `bench/tasks.py` as the reference-mesh generator; `bench/build_launch_assets.py` is the launch-asset generator. This improves provenance, but does not verify every distributed asset. The earliest public source already tracks launch and reference meshes; no media-free release tag was found. The current npm `package.json` explicitly distributes `wasm/sculta.wasm` and builds it via Cargo, so the npm route is not a verified source-only substitute. Keep the previously qualified external native CLI/MCP route; no Gitlink until a clean upstream source boundary and applicable compiled dependency/asset rights are verified.
- **Pixelorama:** current tree still includes GPL installer code and other licenses outside the owner's strict allowlist. Its README directly credits [godot-gdgifexporter](https://github.com/jegor377/godot-gdgifexporter/tree/76bd1f8b3f47ffe977a20673c13a0e16de7c5e61), whose root and two nested LICENSE files were read and are MIT. At that pin, 23 of 24 addon blobs match Pixelorama's nested addon; `converter.gd` differs. The standalone repository also tracks example pictures and GIFs (including `images/for_import/giphy.gif`), with individual rights not verified. Neither full-tree Gitlink is admitted. External Pixelorama binary route remains unchanged.
- **DCC Buddy Unity:** every released tag inspected retains media; current `docs/assets/SOURCES.md` documents historical raster compositions containing Unity identity artwork. Keep external-only pending independently licensed source boundary and security qualification.
- **DCC Buddy Unreal:** the media-free v0.2.0 release lacks a controlling LICENSE. v0.2.10 also lacks one and contains branding SVG. Current MIT root and packaging LICENSE do not resolve retained third-party media rights. Keep external-only.
- **Newer DCC Buddy Blender/Core:** current Blender fixtures include PNGSuite with an explicit permissive permission notice, but that notice is not MIT/Apache-2.0/BSD-3-Clause; current media otherwise remains uncleared. The newer core's product icons and peer-authentication hold remain. Do not upgrade either Gitlink without repeating the exact-tree gate.

## Scoped package admission (2026-12-30)

The whole-repository Gitlink gate is unchanged. The original architecture also permits pinned independent dependencies. Three narrower, text-only upstream package boundaries are now recorded in the machine-readable [source package lock](../source-packages.lock.json), referenced by an exact SHA-256 in the manifest. No archives or source trees were copied into the repository; no runtime, install command, MCP binding or feature was added. These are package/subtree references, not extra Git submodules.

| Locked source | Exact boundary | Verification and restriction |
|---|---|---|
| DCC Buddy Unity 0.19.0 | [upstream source](https://github.com/dcc-mcp/dcc-mcp-unity/tree/e089a6b1b6ba264554625bfbad1add78c845e5e8/src/dcc_mcp_unity), [PyPI wheel](https://pypi.org/project/dcc-mcp-unity/0.19.0/) | Artifact SHA-256 matches PyPI; all 103 entries are UTF-8 text; wheel RECORD hashes and sizes verified; 98 package files match the exact source byte-for-byte, including the embedded UPM package. Root and UPM MIT licenses match exactly. Wheel-only boundary excludes marketing artwork. Dependencies (Core >=0.22.2, websockets and Unity's Newtonsoft JSON package), editor and authentication remain held. |
| Sculta API 0.6.0 | [python/ package](https://github.com/wrong-nebula/sculta/tree/36d0cfe89252ebdfd3bd8918f3783af2e897d275/python) | Three tracked text files, exact Git tree and file hashes, root MIT LICENSE and pyproject MIT declaration. Upstream VCS subdirectory package pin; no verified published PyPI artifact. No prebuilt WASM or meshes in the locked path. Requires independently provided Sculta CLI; whole-tree and compiled/runtime rights remain held. |
| Pixelorama GIF exporter | [addons/gdgifexporter](https://github.com/Orama-Interactive/Pixelorama/tree/f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa/addons/gdgifexporter) | 24 tracked UTF-8 files; every Git blob hash checked. Both exact nested MIT licenses and Pixelorama root MIT preserved. No media, binary, GPL installer, other addons, or standalone upstream sample pictures in this scope. A source-subtree reference only; no whole editor or new adapter. |

DCC Buddy Unreal remains excluded. Its published [0.3.19 wheel](https://pypi.org/project/dcc-mcp-unreal/0.3.19/) matches SHA-256 `a6bb272c2d73f8827dc6c7e1cffc6bdf15de8321f27e940ffca416a30b14f549` but contains `_plugin/Resources/Icon128.png` and no exact LICENSE file; the corresponding release tag also lacks a controlling LICENSE. The current MIT-pinned repository's Python package has 267 text files but its Blueprint skill expressly attributes patterns to chongdashu/unreal-mcp without an exact source revision. Moreover, its wheel build force-includes the native plugin. The current source icon provenance document explains that the icon is generated from project artwork without the Epic mark, but does not clear all separate media or distribution terms. No Unreal package or Gitlink admitted. Runtime qualification stays held independently.

The lock is an offline admission record, not an installer or a claim that all transitive dependencies are verified. The existing audit checks manifest/lock consistency, exact notice hashes and inert admission; it does not contact upstream or rerun artifact inspection on every invocation.

## Native Unreal and release-wheel follow-up (2026-12-30)

The whole-tree gate and feature freeze remain unchanged. Three additional **inert** package/code boundaries are now pinned in the existing source package lock. These are references to exact upstream source, not additional Gitlinks or installed runtimes.

| Reference | Exact pin | Evidence |
|---|---|---|
| [DCC Buddy Unreal native C++ source](https://github.com/dcc-mcp/dcc-mcp-unreal/tree/313058415cd82a65e6dc459b306e7efcf1fe99ae/unreal/plugin/Source) | 313058415cd82a65e6dc459b306e7efcf1fe99ae; tree 24a9970f1787ffb8664abd5914d339d1255a87b8 | 12 UTF-8 source files; each Git blob and SHA-256 checked. Exact MIT root and Fab packaging license and author NOTICE retained. No icon, generated package, SDK, binary or Python skill included. Native code reference only, not an independently buildable plugin package. |
| [DCC Buddy Blender 0.2.35](https://pypi.org/project/dcc-mcp-blender/0.2.35/) | [release source f4321fd9d0174adcbc05eaf6822b606e6a70d5af](https://github.com/dcc-mcp/dcc-mcp-blender/tree/f4321fd9d0174adcbc05eaf6822b606e6a70d5af/src/dcc_mcp_blender); tree 0a6055befc7d708e295fa9277e4102a99329f0f5 | Wheel SHA-256 matches PyPI, all 702 records verified, UTF-8 only; all 697 package files match the exact release source, no omitted files. Exact MIT LICENSE matches. Core >=0.22.6,<0.23.0, editor, dependency and endpoint acceptance remain held. |
| [Coplay Unity server 10.4.0](https://pypi.org/project/mcpforunityserver/10.4.0/) | [release source a2918e7255010d5dfa7ce0dfc149f4411635f228](https://github.com/CoplayDev/unity-mcp/tree/a2918e7255010d5dfa7ce0dfc149f4411635f228/Server/src); tree 7c5cf688c0980a0d5a1ee8d473aca90325e72736 | Wheel SHA-256 matches PyPI; 144 records verified, UTF-8 only; all 138 payload files match exact release source. Two source-only text files omitted by the package (`__init__.py` and CLI usage guide), both audited and pinned in the source inventory. Root and Server/LICENSE match the included exact MIT text. The separately licensed Unity editor package is excluded. |

Unreal attribution resolution: the first Blueprint skill attribution is at [602038a25e1ee4debedcd3aa6e4b0d716bd62bb9](https://github.com/dcc-mcp/dcc-mcp-unreal/commit/602038a25e1ee4debedcd3aa6e4b0d716bd62bb9) (2026-07-21). The cited [chongdashu/unreal-mcp repository](https://github.com/chongdashu/unreal-mcp/tree/4e5f00da50733190481311e254d16d137a84ef33) had its most recent primary-branch commit on 2025-04-22. README states MIT but the exact tree contains no LICENSE, COPYING or NOTICE file, so the strict gate does not accept that attribution as a cleared derivative-source license. A bounded comparison of its four Blueprint C++ implementation/header files with the 12 native source files above found zero matching sequences of four normalized substantive lines (whitespace removed, comments/includes and lines shorter than 20 characters excluded). This is a screening result, not proof of independent authorship or a complete legal similarity analysis. The attributed Python skill is outside the admitted native path. The root NOTICE expressly covers repository-owned source, with third-party rights retained. The Python package and full Unreal distribution therefore stay held; PyPI still provides 0.3.19 without an exact LICENSE.

Core 0.22.7's pure Python wheel has exact MIT root license and no binary/media members, but its generated `THIRD_PARTY_LICENSES.txt` reports 710 Cargo packages, including license alternatives outside the strict allowlist. The wheel's notice expressly describes third-party release components; it depends on dcc-mcp-server. The release's actual transitive inventory and applicable license selections are not cleared. No new Core package admitted. The existing older inert Gitlink remains unchanged.

All new source package records are offline locks only. No wheels, SDKs, package installers, or source snapshots were copied to main; no runtime was activated.

## Core, Unreal skill and Sculta source-boundary follow-up (2026-12-30)

Ten additional code/skill source boundaries are recorded in the existing exact-hash package lock. These are scoped references into three previously discovered repositories, **not ten new repositories**, whole upstream distributions, new functions or installed MCP services. The same MIT-only scoped-source gate applies.

| Source boundary | Exact pin / file count | Admission evidence |
|---|---|---|
| [DCC Buddy Core Python source](https://github.com/dcc-mcp/dcc-mcp-core/tree/5e4466b6043b48a3f61ebb24681da6574445ec80/python/dcc_mcp_core) | 5e4466b6043b48a3f61ebb24681da6574445ec80 / 288 | The 0.22.7 release's generated third-party notice names this exact source revision (a descendant of the release tag). All 288 tracked Python package files match the pure wheel byte-for-byte at this commit, with no omitted source files. The two additional generated release notice files are not part of this source tree. Exact root MIT LICENSE and NOTICE preserved. No native extension, server, bundled dependency, generated inventory or admin-ui assets admitted. The full wheel and native release remain held. |
| [Unreal actors, assets, level, PIE and playtest-agent](https://github.com/dcc-mcp/dcc-mcp-unreal/tree/313058415cd82a65e6dc459b306e7efcf1fe99ae/src/dcc_mcp_unreal/skills) | 313058415cd82a65e6dc459b306e7efcf1fe99ae / 11, 23, 10, 12, 8 respectively | Five distinct existing domain skill directories have explicit MIT skill metadata and exact repository MIT LICENSE and NOTICE. All tracked files in these scopes are UTF-8 source or configuration; exact Git blob and SHA-256 checked. No attributed Blueprint skill, native plugin, proprietary SDK, installed editor or other skill activated. The other domain skills were not added; the existing scene, asset and playtest scope is unchanged. |
| [Sculta CLI, MCP, language and core Rust source](https://github.com/wrong-nebula/sculta/tree/36d0cfe89252ebdfd3bd8918f3783af2e897d275/crates) | 36d0cfe89252ebdfd3bd8918f3783af2e897d275 / 20, 3, 54, 60 respectively | CLI/MCP/language crate metadata inherits the root workspace MIT license; the core `src/` path is root MIT source. These exact scopes are text-only and exclude all compiled WASM, reference meshes, core fixtures and vendored fastlibjpeg. Every tracked blob and SHA-256 checked; no denylisted license declaration or external-source attribution identified in the scoped scan. Not standalone buildable packages without the external workspace/dependencies. |

The Core wheel was not admitted: its generated release inventory still covers third-party packages and runtime dependencies that require separate license choices. Nothing in the scope lock changes the negative peer-authentication test. The Unreal upstream Blueprint attribution still lacks an exact controlling LICENSE; neither the complete Python package nor the full editor plugin is admitted.

Ludo CLI source-only boundary was also examined at `1746cf5f53dc32cdd4a7dd27fa43e617135bbe83`: its 97-file `src/` tree is text-only but explicitly contains minimp3 CC0-derived code (`src/toolbox/mp3-tables.ts`, `src/toolbox/mp3.ts`) and separately attributed codecs. That is outside the current strict source allowlist; do not admit the entire subtree or broaden the policy. Its prior external-only disposition stands.

All package locks remain inert; no builds, upstream package code, installs, or additional engine controls were performed.

## Isolated router and remaining clean source boundaries (2026-12-30)

A genuine whole-tree admission is now pinned at `isolated/awesome-gamedev-agent-skills`: [v1.0.0, 68622882bc0f969b304558928321a5f8c09c86a3](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/68622882bc0f969b304558928321a5f8c09c86a3). All 143 tracked files are text/configuration; no nested controlling licenses, media, prebuilt artifacts, symlinks or nested Gitlinks were found. Exact Apache-2.0 LICENSE and author NOTICE verified and preserved. The NOTICE expressly identifies original skills, no copied code/text from other skill collections, and descriptive trademark use only. The historical release advertises 62 skills plus router; no claim is made that these methods are all runtime-qualified. The newer website-font/sponsor-artwork pin stays external-only. No install or automatic routing is authorized.

Five additional MIT source-only locks in four existing upstream candidates:

| Scope | Exact pin / files | Evidence and exclusions |
|---|---|---|
| [Unity Agent Client editor package](https://github.com/nuskey8/UnityAgentClient/tree/e1ae59b57256c40958811a6e03e6c5cd6bac0f07/Assets/UnityAgentClient) | e1ae59b57256c40958811a6e03e6c5cd6bac0f07 / 23 | Embedded package manifest identifies 0.1.0; text-only source and metadata, root MIT; excludes separate NuGet-installed DLLs, project/runtime and security qualification. |
| [GodSVG source](https://github.com/MewPurPur/GodSVG/tree/53bda45eceead3cd810c869e7f1df030441173cc/src) | 53bda45eceead3cd810c869e7f1df030441173cc / 487 | Text-only Godot scripts/scenes and metadata; exact root MIT. License-display code references external OFL and Apache font paths; no font or other media files within the scope. Whole application and asset distribution remain external. |
| [Vecto3d library](https://github.com/lakshaybhushan/vecto3d/tree/d8078ffb7df9e03c32bad0c58f6dad743b0bafd7/lib) | d8078ffb7df9e03c32bad0c58f6dad743b0bafd7 / 13 | Text-only TypeScript library (export, sanitization, caching, utility source), exact root MIT; no soundtrack, fonts, textures, app or dependency packages. |
| [TRELLIS.2 O-Voxel Python](https://github.com/microsoft/TRELLIS.2/tree/75fbf0183001ed9876c8dbb35de6b68552ee08bd/o-voxel/o_voxel) and [native source](https://github.com/microsoft/TRELLIS.2/tree/75fbf0183001ed9876c8dbb35de6b68552ee08bd/o-voxel/src) | 75fbf0183001ed9876c8dbb35de6b68552ee08bd / 11 and 22 | Text-only Python and C++/CUDA sources; exact root MIT with native headers expressly MIT. Excludes Eigen third-party Gitlink, reference image, HDRIs, weights, external SDK and compiled dependencies. Wider trellis2 module has an unpinned GLIDE source link; held. Neither scoped path is an independently installable full package. |

All scoped files checked against their Git blob hash and SHA-256. No package, code snapshot, models, asset or executable copied to main. The exact source paths are inert locks only. Chatterbox v0.1.2 has Apache headers and separately attributed, unpinned source adaptations; earliest inspected Media Production Skills remains held for credited derivative-source rights. Kokoro has no media-free release tag identified; model and voice rights remain separate. No policy exceptions or feature expansion.

## Chatterbox, Kokoro and TRELLIS.2 source attribution follow-up (2026-12-30)

This follow-up supersedes the earlier held status only for the exact scopes below. Whole-repository, dependency, media and runtime holds remain in force.

| Source scope | Exact pin / files | Admission and exclusions |
|---|---|---|
| [Chatterbox t3](https://github.com/resemble-ai/chatterbox/tree/cc812d31d4a9b05452a1b906b086f5417a4cbd4a/src/chatterbox/models/t3), s3tokenizer, tokenizers | cc812d31d4a9b05452a1b906b086f5417a4cbd4a / 8, 2, 2 | MIT root; text-only code, checked Git blob and SHA-256 for each file; no separate third-party attribution in these scopes. Voice encoder references Real-Time-Voice-Cloning without exact pin; s3gen carries mixed headers and source references; full wheel, models and voices not admitted. |
| [TRELLIS.2 model source](https://github.com/microsoft/TRELLIS.2/tree/75fbf0183001ed9876c8dbb35de6b68552ee08bd/trellis2) | 75fbf0183001ed9876c8dbb35de6b68552ee08bd / 93 | MIT root; TimestepEmbedder adaptation expressly references GLIDE. The referenced [nn.py](https://github.com/openai/glide-text2im/blob/69b530740eb6cef69442d6180579ef5ba9ef063e/glide_text2im/nn.py) is unchanged since 2021, with exact MIT license at 2022-03-21 revision predating TRELLIS.2. Preserve both exact notices; no weights, HDRIs, vendor Gitlinks, native packages or dependencies. |
| [Kokoro Python code](https://github.com/hexgrad/kokoro/tree/dfb907a02bba8152ca444717ca5d78747ccb4bec/kokoro) | dfb907a02bba8152ca444717ca5d78747ccb4bec / 7 | Apache-2.0 root, version 0.9.4 source. Explicit StyleTTS2 adaptations in istftnet.py and modules.py reference four source files; all four last changed in 2023 at or before [MIT upstream revision 5cedc71](https://github.com/yl4579/StyleTTS2/tree/5cedc71c333f8d8b8551ca59378bdcc7af4c9529) dated 2024-03-06, before Kokoro's initial relevant commits in January 2025. Exact upstream notice and file hashes preserved; not a claim of the precise historical checkout used by the author. |
| [Kokoro JavaScript code](https://github.com/hexgrad/kokoro/tree/dfb907a02bba8152ca444717ca5d78747ccb4bec/kokoro.js/src) | dfb907a02bba8152ca444717ca5d78747ccb4bec / 4 | Apache-2.0 root and package metadata version 1.2.1; text-only source, excludes separately stored voice binaries, models, dependencies and built distribution. |

Kokoro's Python and JavaScript paths are recorded in a distinct isolated-source-packages.lock.json registry; the existing MIT-only source gate is unchanged. Isolation is source-only, external-process-only, runtime disabled. The PyPI Kokoro 0.9.4 wheel (SHA-256 a129dc6364a286bd6a92c396e9862459d3d3e45f2c15596ed5a94dcee5789efd) contains no voice binaries but three Python files differ from the audited source commit; artifact admission withheld. Previous bounded opt-in runtime evidence is unrelated to source admission and does not authorize new execution.

All six scopes are lock references with exact tree and file hashes, not copied source or installable packages. No new Gitlink, runtime binding, feature, model download, or dependency installation; strict license audit and negative isolation tests apply.

## GameFactory-3A isolated admission (2026-12-30)

[OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/tree/b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5), pin `b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5`, 2026-12-29, 2,040 stars at discovery. Exact tree `4af193904ddd5031e89d5709982ab2974126db86`, root LICENSE blob `211addd7d61a58cd64b8037096ec3a9ee0302aa3`: Apache-2.0, Copyright 2026 OpenDCAI. All 1,297 tracked paths enumerated; no nested Gitlinks or symlinks, two PNG files, no additional LICENSE/NOTICE files. The root grant does not override the documented third-party source obligations.

**Admitted:** 50 disjoint git-subtree source-only references (769 exact files), all UTF-8 text, with per-file SHA-256 and Git blob SHA, full source tree SHA and exact notices in the existing isolated registry. No changes to the license allowlist, no upstream code copied to main, no dependency installation or runtime/MCP activation. Skills, pipelines, engine adapter code, model wrappers and operators are not a self-contained executable distribution. External APIs, model weights, assets and engine SDKs require independent qualification.

| Scope family | Exact covered source |
|---|---|
| Agent skills, common and pipeline | `agent_skills`, `common`, `pipeline` |
| Engine adapters | Complete text subtrees for Blender, browser serving, Three.js and engine-common. Unity, Unreal and Godot: assets, examples, playtest, saves, plugins where present; selected Unity VFX runtime and Unreal VFX editor/plugin subtrees. Root-level scripts in the partially admitted adapters are not included. |
| Model wrappers | Common, audio, CG video, image, motion, reasoning, tools, unified model; source code only. The Woosh wrapper is Apache-2.0 source; **its CC-BY-NC weights remain explicitly excluded**. |
| Asset operators | Object editing/templates/model cleanup, scene code/model/pointcloud, procedural motion, audio/video/T-pose/UI/VFX/input; source only. |
| Evaluation | GPU-free smoke harness and stubs under `test/harness`; no claim that GameBench or native editor runs passed. |
| Copied TRELLIS/O-Voxel | 74 TRELLIS Python files (72 exact matches, 2 local modifications to image feature extractor and pipeline weight-loading); 11 O-Voxel Python, 22 native, 5 example files all byte-exact to MIT upstream `75fbf0183001ed9876c8dbb35de6b68552ee08bd`. Preserve original MIT notice plus Apache root; GLIDE MIT notice at `69b530740eb6cef69442d6180579ef5ba9ef063e` for TRELLIS timestep adaptation. No native build or weights. |

**Not admitted:** whole repository Gitlink; copied Tencent HunyuanWorld-Mirror subtree under its separately declared community license; Unity effect-tree VFX contains an explicit port of CPython random (PSF terms outside allowlist, exact attribution not cleared); Godot/UE effect-tree trees include unqualified PNG LUT and shader provenance; `operators/gen_3d_object/funcs/code/code_asset.py` credits unpinned img2threejs adaptation; motion retarget utility credits unpinned Puppeteer adaptation. Exclude asset catalogs and test-data prompts, model wrapper parent directories with mixed vendor trees, installer scripts, extension/reverse-engineering directories, and any other unlisted paths. Source references to proprietary SDKs, external or BYOK APIs and noncommercial checkpoints do not admit those materials. Direct file lists, exact boundaries and full license evidence live in [isolated-source-packages.lock.json](../isolated-source-packages.lock.json).

The scope is source admission only. The strict MIT-only external Gitlink and existing isolated Apache/BSD gate remain unchanged.

## GameFactory-3A VFX, geometry and motion follow-up (2026-12-30)

Same exact source pin `b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5`. Five isolated file-selection boundaries admit 99 additional text source files, without copying them. The selected and excluded inventories are disjoint and together reconstruct the full pinned Git subtree SHA; every excluded path carries its exact blob and reason. This license-audit-only refinement leaves the MIT and Apache/BSD allowlists, no-runtime rule, and all feature boundaries unchanged.

| Scope | New files | Exclusions |
|---|---:|---|
| Godot VFX | 39 | PNG LUT; VAT shader bodies from external fluid masters. |
| Unreal VFX | 15 | PNG LUT; eight already-admitted editor/plugin source files. |
| Unity VFX | 31 | CPython random port, fluid/VAT master-derived shaders, unqualified post/tonemap and lighting sources; two previously admitted runtime files. |
| Geometry code | 2 | 17 previously admitted template files. Explicit img2threejs attribution resolved to a historical Apache-2.0 source snapshot `1df8b89281bb2f2d940ee82bad64d48a870690da` dated 2026-08-25, prior to the first GameFactory code_asset.py commit (2026-08-26). Exact root license and five relevant geometry/review files pinned. The author's exact historical checkout is not claimed. |
| Motion utilities | 12 | 40 already-admitted procedural files; noncommercial motion fetching route and rig_io.py held. Puppeteer exact Apache-2.0 root at `1c0f9fc6ad209667a0ec5ceac9b59964938a8b51`, dated 2025-09-19; export.py is present, but the separately credited export_glb.py could not be recovered from inspected upstream history. |

The selected VFX sources reference authored shader blocks and executor functions at this same GameFactory commit. Unverified external source bodies, exported engine content, dataset, LUT, SDKs and model weights are not admitted. Source-only selections are incomplete runtime packages; no shader compilation, editor playtest, dependency installation or runtime promotion is claimed.

Updated GameFactory count: 55 isolated boundaries / 868 unique files. Prior admission evidence is retained; this follow-up supersedes the earlier blanket holds only for the explicitly selected files.

## GameFactory-3A shader and Puppeteer provenance follow-up (2026-12-30)

The Inverse-VFX dataset at [89f1751925f2d8dc4a4f084b688a77f406ff4470](https://huggingface.co/datasets/dongyu2005/Inverse-VFX/tree/89f1751925f2d8dc4a4f084b688a77f406ff4470) separates MIT executor code from CC-BY-4.0 dataset and author-made assets. Retrieved actual `executor_unity/LICENSE`, `executor_godot/LICENSE` and `executor_ue/LICENSE` at that immutable revision; each is MIT, Copyright (c) 2026 Dongge Yu, SHA-256 `3aa3a0f7edf62c01a23d6ba51335a23b5e7b3e367ad600c9a26421f99e02f569`. No assets or full dataset were downloaded.

- **Admitted:** Unity `UeParityLighting.hlsl` at the existing GameFactory pin. Exact upstream source equals the GameFactory blob after CRLF-to-LF normalization; it implements lighting via Unity APIs without copying Epic shader bodies. The actual MIT notice and upstream raw file digest are recorded in the isolated lock. GameFactory remains Apache-2.0 isolated, now 55 boundaries / 869 unique files.
- **Held:** `UeFluid.shader`, `UeFluidNodes.hlsl`, `UeVat.shader` and Godot `vat_shaders.py`. The dataset releases executor code under MIT but the fluid-master generation scripts are explicitly absent; the master material assets have separate terms. The derived HLSL needs exact permissive provenance for those master bodies; matching a published port does not resolve that chain.
- **Held:** `UePost.shader`, `ParityTonemap.hlsl`, `ParityScreen.shader`. The upstream copies confirm corresponding source, but the code explicitly references Unreal FilmToneMap/CombineLUT and engine post-processing sources. No permissive grant for any copied engine shader bodies is established.
- **Held:** both binary LUT references; CPython-derived `PyRandom.cs`; the noncommercial motion-fetching route. No policy exception.
- **Held:** `rig_io.py`. Official Seed3D/Puppeteer Apache-2.0 pin `1c0f9fc6ad209667a0ec5ceac9b59964938a8b51` contains `export.py`, but the separately credited `export_glb.py` is absent from the inspected history. A public search did not establish its source. Require exact upstream file/revision and controlling notice or upstream clarification.

No runtime promotion, shader compilation, native editor testing, dependency installation or feature expansion.

### Upstream clarification requested (2026-12-30)

[OpenDCAI/GameFactory-3A #121](https://github.com/OpenDCAI/GameFactory-3A/issues/121) is the active upstream request for the remaining shader and retarget-source provenance. It asks for exact source revisions and controlling permissive notices for the fluid/VAT custom HLSL, Unreal-derived post-processing blocks, and separately credited Puppeteer exporter. It was open with zero comments on submission verification; a request is not a license grant.

Additional verification: both GameFactory's live default branch and the inspected pin are `b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5`. Its motion installer explicitly pins [Seed3D/Puppeteer](https://github.com/Seed3D/Puppeteer) at `1c0f9fc6ad209667a0ec5ceac9b59964938a8b51`. The newly inspected advertised PR heads `717589133c490c20792ffec8ad192648a73dbd2e` (#4) and `7a0976ad9fb23af7d3e0ba54c177edc8faf0d3f0` (#26) contain `export.py` but no `export_glb.py` anywhere in their reachable history. The GameFactory `rig_io.py` attribution first appears at `b2873aa031abae76ed46dd8025aeb281bd255550` (2026-08-11). An attempt to ask Seed3D directly returned GitHub HTTP 403; no Seed3D issue was created. Do not infer that the missing file never existed or that it shares the root license.

**Acceptance:** await an authoritative maintainer reply or a pinned exact source with controlling permissive notices; verify the applicable rights and record digests before moving any held file into the existing file selections. No license exception, new component, model/asset, or runtime admission. GameFactory remains at 55 isolated boundaries / 869 unique files.

## North Star-aligned scoped source qualification (2026-12-30)

The owner-approved [North Star and contribution policy](../GOVERNANCE.md#north-star-and-admission-objective) requires coverage of existing game-development capabilities, not repository count. Two incremental MIT source boundaries qualify without expanding features or activation:

| Scope | Exact evidence | Capability and limitations |
|---|---|---|
| Chatterbox voice encoder | Four Python files at `cc812d31d4a9b05452a1b906b086f5417a4cbd4a`; explicit Real-Time-Voice-Cloning attribution. Retrieved exact [historical MIT LICENSE.md](https://github.com/CorentinJ/Real-Time-Voice-Cloning/blob/911679d0c27fb57cde8ef2b5967e9ed2dd543e10/LICENSE.md) at 2024-05-29 revision `911679d0c27fb57cde8ef2b5967e9ed2dd543e10`, predating Chatterbox's initial 2025-05-28 commit. Source algorithms and LSTM/embedding implementation correspond to upstream encoder inference and model; five related upstream encoder source digests pinned and original authors' notice preserved. | Complements already-admitted NPC speech model source; no precise historical checkout asserted, no voice cloning, inference, model weights, datasets, training material or runtime admission. S3Gen remains held for separately attributed mixed source. |
| TRELLIS.2 O-Voxel conversion examples | Five UTF-8 Python files at `75fbf0183001ed9876c8dbb35de6b68552ee08bd`, exact root MIT LICENSE, no separate declaration in boundary. | Documents how the already-admitted Python/native source converts voxel data to mesh/GLB. Inert examples only; one references an external helmet asset; no asset download, model weight, CUDA execution or dependency installation. |

Ludo CLI stays external-only: its MIT skill is an operational service/installation/payment guide rather than a differentiated source package under the current freeze, and its mixed toolbox/TTY source has no newly cleared whole subtree. No license-policy change. The 27 MIT scoped locks are immutable references, not bundled runtime components. No new upstream communication was submitted.

## Existing engine-entrypoint and palette source qualification (2026-12-30)

Two complementary source boundaries are admitted against the North Star; no new runtime, integration feature or discovery scope.

- **GameFactory-3A engine entrypoints:** 27 previously unadmitted root Python files in `engine_adapters/` and directly inside Godot, Unity and Unreal adapter directories at `b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5`. These include shared CLI, native launcher, project, build and runtime glue, completing more of the source reference around existing qualified adapter subtrees. Exact Apache-2.0 root license, UTF-8 source, syntax parsed without executing code, explicit attribution scan, Git blob and SHA-256 for each file. The selected/excluded partition reconstructs the whole 473-file engine_adapters tree; previously admitted files and all VFX holds remain excluded from the new selection. No engine binaries, editor execution, dependency install or claims of runtime qualification. GameFactory now 56 isolated boundaries / 896 unique files. Upstream #121 remains open with no comments at this review.
- **Pixelorama palette tools:** 15 GDScript, scene and UID files at `f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa`, exact MIT root. `Palette.gd` explicitly cites Björn Ottosson's color conversion source. The published coefficients and toe function correspond to `misc/colorpicker/colorconversion.js` at historical [2021-09-08 revision](https://github.com/bottosson/bottosson.github.io/tree/d69831edb90ffdcd08b7e64da3c5405acd48ad2c/misc/colorpicker), which includes exact MIT `License.txt`. Preserve both notices and source digest; no claim of the author's exact checkout. References to external editor resources are not admitted. This extends existing pixel-art palette workflows without bundling fonts, media, addons or the Pixelorama editor.

Registry totals: 28 MIT scoped references and 58 isolated Apache-2.0 source boundaries. No upstream communications submitted; existing blockers and owner approval boundary remain in force.

### Existing object, scene and motion routing source qualification (2026-12-30)

- **GameFactory-3A operator dispatchers:** six direct Python files in the existing object, scene and motion operator directories at `b185ac5bc627fb5ebd0d4588a3d39b9c056bd8c5`. These describe how generation, existing geometry, rigging and procedural action paths are selected and handed off. The complete 149-file operators tree is partitioned; all nested files, including previously held motion fetch, load and placement sources, are excluded from this selection.
- **GameFactory-3A object model wrappers:** seven direct Python files at the same pin, covering the local TRELLIS.2 adapter and the Hi3D, Hunyuan3D, Meshy, Rodin and Tripo API adapters and registry. The complete object-model tree is partitioned: all nested code, assets, model weights and native dependencies remain outside this selection. Cloud adapters are upstream source references only, not a redistribution of proprietary services or an authorization to activate BYOK APIs. Scene-model wrappers are not admitted in this pass.
- Both boundaries use the exact Apache-2.0 root license and notice, verified UTF-8 Python syntax, source attribution scan, per-file Git blob and SHA-256 and complete excluded-path inventories. Imports and referenced software are not implied to be qualified. Neither upstream code nor models were executed or downloaded for a runtime test.

The two additions address already identified asset-generation routing gaps without changing orchestration behavior. Registry totals: 28 scoped MIT references and 60 isolated Apache-2.0 boundaries (58 GameFactory-3A boundaries, 909 unique files; two Kokoro boundaries). Existing holds, including upstream #121, remain unchanged. No upstream communication or runtime activation authorized by this admission.

### Existing pixel-art and regression source qualification (2026-12-30)

- **Pixelorama:** the exact [MIT root LICENSE](https://github.com/Orama-Interactive/Pixelorama/blob/f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa/LICENSE) covers four additional scoped subtrees at the existing pin: `src/Classes/Cels` (12 files), `src/Classes/Layers` (12), `src/Tools/UtilityTools` (21), and `src/Tools/3DTools` (3). The 48 files are UTF-8 GDScript, scene and UID text; exact Git blobs and SHA-256 verified, no nested license or embedded binary/media files identified. The cel and blend-mode glossary links are informational references, not claims to redistribute Wikipedia text. Scene resource references are not admitted assets. These scopes provide existing tileset, sprite/layer, editing and shape workflow source references, not executable editor features. The full tool and class trees remain held: the flood fill references Allegro, BaseTool references an external drawable-textures example, curve/polygon tools cite a Reddit implementation, and the parser/OBJ classes have additional third-party provenance. No assumption of a permissive derivative license.
- **GameFactory-3A:** 12 root Python regression-test sources at the existing Apache-2.0 pin, covering the native engine adapter, entrypoint, Godot, browser and Unreal input contracts, mesh cleanup, mock 3D API calls and Hi3D/Hunyuan3D/Rodin/Meshy/Tripo recovery paths. Exact root notice, UTF-8/AST checks, attribution screening, Git blob and SHA-256 inventory; complete 67-file test-tree partition (55 excluded). Tests are source reference only; no upstream runtime or tests were executed, no assets, media, editor, external APIs, models or dependencies fetched for execution. Scene-model wrappers remain held because upstream preprocessing/provenance and vendor source have not been independently cleared. Existing shader and motion holds remain unchanged.
- **Admission integrity:** README source-inventory counts are checked against the manifest and both lock files by the repository regression suite. This is an admission consistency test, not a new product feature.

Current inventory: 32 scoped MIT source/package references; 61 isolated Apache-2.0 source references (59 GameFactory scopes / 921 unique files, two Kokoro scopes). Feature expansion, runtime promotion and upstream communications remain paused.

### Existing animation, canvas and regression qualification (2026-12-30)

- Pixelorama animation timeline (54 files): explicit scroll implementation attribution resolved against [Godot 3.5-stable exact MIT LICENSE.txt](https://github.com/godotengine/godot/blob/991bb6ac74ac8c09d7683041b50a8ced3a2defb1/LICENSE.txt) and its `scene/gui/scroll_container.cpp`. The 2022-10-21 Pixelorama timeline commit already contains the matching horizontal min/max scroll formula and displacement; Godot 3.5 predates it (2022-08-05). The page divisor constant corresponds to Godot 4.5-stable `scene/gui/scroll_bar.h` at `876b290332ec6f2e6d173d08162a02aa7e6ca46d` (2025-09-15); preserve its exact MIT LICENSE.txt too. The PR cited for the numeric pan multiplier returned 404; the cited value is a single numeric constant, not an imported code body. No claim of the precise historical checkout. The empty ImageTexture resource in AnimationTimeline.tscn has no embedded image data. Both original licenses and historical source blob and SHA-256 hashes are locked.
- Pixelorama canvas (51), canvas preview (3), perspective editor (12), reference image tools (10), recorder (3), color picker (3): additional exact MIT text-only UI source subtrees at existing pin; no media or embedded byte data, no third-party implementation attribution identified in these six scoped screens/tools. Scene resource references are not included assets. Total 136 files across seven scopes. Full shader/drawing/parser and mixed editor distribution holds remain. The rotation shader attribution chain includes OmniScale and cleanEdge; no blanket clearance.
- GameFactory-3A: four additional Apache-2.0 regression sources for scene code generation, mock audio API contracts, browser-serving CG video and native Three.js recording at the existing pin; AST checked, full 67-file test tree partition (63 exclusions). No upstream tests executed, assets or external services accessed. Upstream #121 rechecked: open, zero comments. VFX shader, Puppeteer and other unresolved holds unchanged.
- The owner-directed capability-first referral guidance is documented in README and agent routing: official licensed external channels may be recommended for demonstrably better tools without relaxing admission, runtime or provenance gates. Held material remains reference-only for evaluation.

Totals: 39 scoped MIT source/package references; 62 isolated Apache-2.0 source references (60 GameFactory scopes / 925 files, two Kokoro scopes). No upstream communication, runtime activation or feature expansion.

## Editor-control provenance and external referrals (2026-12-30)

- **Pixelorama:** 59 additional text files across four disjoint MIT subtrees at `f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa`: `src/UI/Nodes` (38), `src/UI/Buttons` (12), `src/UI/GlobalToolOptions` (5), `src/UI/ToolsPanel` (4). Exact root MIT notice and source hashes retained, no embedded binaries or media identified. Nodes contain explicit Material Maker derivative credits. The historical [Material Maker 0.99 MIT LICENSE.md](https://github.com/RodZill4/material-maker/blob/7f3b8f0e6c63dc924ee6a2923574c01c0c3437d0/LICENSE.md) predates the 2022 gradient and 2023 max/min editor additions; corresponding gradient cursor class, polygon drawing and cursor/continuous-change logic match. [Material Maker 1.4a1 MIT LICENSE.md](https://github.com/RodZill4/material-maker/blob/5dbd41da982dec4a165fc7da36a6977a3d917f42/LICENSE.md) (2024-11-02) predates the December 2024 curve editor addition; control point bounds and movement, curve view/editor routines and slope point vector logic correspond. Both exact notices and five upstream source file hashes are recorded. This is historical provenance, not a claim of the exact checkout used by Pixelorama. External referenced assets and full editor remain excluded.
- **GameFactory-3A:** four additional Apache-2.0 regression/example source files at the existing pin for rigid asset composition, asset catalogue, mocked Hugging Face scene acquisition, and the Godot installer contract. AST and attribution checked; full 67-file test tree partition with 63 exclusions. No upstream tests, installer, network calls, assets or runtime executed. Upstream #121 comments rechecked: zero; existing shader and Puppeteer holds unchanged.
- **Held:** SmartSlicer region unpacker attributes Pixelorama flood fill and Allegro 4.2.1 flood code; immediate MIT addon license is insufficient to clear this chain. No additional addon, vendor assets or editor distribution admitted.
- **External referrals:** [capability-specific guide](EXTERNAL_REFERRALS.md) records official upstream channels, conditional benefits, verified boundaries, and independently authorized next steps. No license exception, new runtime or feature.

Current totals: 43 scoped MIT source/package references, 63 isolated Apache-2.0 source references (61 GameFactory scopes / 929 unique files, two Kokoro scopes). No new Gitlinks, vendored source, upstream communications or runtime activation.
