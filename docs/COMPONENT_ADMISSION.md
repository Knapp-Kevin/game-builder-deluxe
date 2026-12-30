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
