# Zero-cost character tool qualification

**2027-01-01 | Original baseline scope:** independent, zero-incremental-cost research and opt-in native diagnostic evidence. Feature development and runtime expansion remain frozen. No third-party addon, model, asset, dependency, or service was installed, downloaded, activated, or purchased in the original baseline; subsequent isolated executions and their distinct acquisition scopes are recorded in the linked follow-ups. No source scope admitted; all source, model, asset and runtime admission gates remain unchanged. These are additional leads, not an assertion that a realistic character has been delivered.

## 1. Ranked routes for practical delivery

Historical initial research ranking, retained as evidence of the original baseline, not the current execution order or an up-to-date qualification claim. The executed follow-ups and asset-first disposition below supersede this initial ranking. Ranked by next useful experiment, not popularity or paper metrics. "Source reviewed" means specific pinned files read, not full dependency/license inventory or executable acceptance. "Listing reviewed" means publisher metadata only; exact delivered files are not inspected. The project must separately authorize acquisition and confirm rights, availability, cost and fit.

| Priority | Candidate | What it actually contributes | Evidence and limits |
|---|---|---|---|
| 1 | [FreeSewing Jaeger](https://freesewing.eu/docs/designs/jaeger/) and [Simon](https://freesewing.eu/docs/designs/simon/) + independent [Blender](https://www.blender.org/) | Measurement-based sport-coat and button-down shirt sewing patterns; precise separate garment panels, rather than primitive torso shells. Modify collar, lapels, closure and fit. Blender native sewing, fitting and skinning are the downstream route. | MIT historical mirror source reviewed at [8a8de5a](https://github.com/freesewing/freesewing/tree/8a8de5a271d9823bb393735a41dd3993cf5bcf4b): root LICENSE, both design package manifests (4.0.0, MIT) and src/index.mjs. Upstream moved to [Codeberg](https://codeberg.org/freesewing/freesewing). Re-pin there and audit required design/core packages before use. Patterns are not meshes or cloth simulations. Pattern generation/import and a tailored garment were **not run**. |
| 2 | [MakeHuman Community suits01](https://static.makehumancommunity.org/assets/assetpacks/suits01.html) by Margaret Toigo; [Suit Jacket Base Mesh](https://sketchfab.com/3d-models/suit-jacket-base-mesh-4163d216b0c640d4ab6edfc5951e5eac) by Nikpmuq | Ready-made garment geometry may shorten the route: eight CC0-listed suits, including male single/double-breasted variants; the other listing is an editable, deliberately simple CC BY jacket base. | Listing reviewed only. Inspect actual archive and license/attribution, separate shirt, collar, fit, topology, permission and file availability. Not evidence of a realistic open-collar outfit, and no need to adopt the associated body generator. CC0/CC BY assets stay outside this repository's source admission boundary. |
| 3 | [ambientCG](https://docs.ambientcg.com/license/) [Fabric 017](https://ambientcg.com/view?id=Fabric017) and [Fabric 019](https://ambientcg.com/view?id=Fabric019) | CC0 woven fabric PBR material examples; useful for textile microstructure and controlled recoloring, not geometry. | Publisher license and material listings reviewed, exact download bytes not inspected. Use independently in a project only after rights/source checks. No claim these match a particular reference or that any fabric has been applied. |
| 4 | [GarmentCode](https://github.com/maria-korosteleva/GarmentCode/tree/3b3c23cff7fb541238da3bfa3dbe8263ab8a97eb) | Programmatic parametric garment geometry, panel edges and sewing interfaces; candidate when repeatedly producing fitted wardrobes at scale. | MIT root and selected source reviewed. Setup 2.0.2 declares substantial scientific/geometry dependencies; simulation, bodies, datasets and assets have separate requirements. Not installed/run; defer until the simpler pattern route demonstrates value. |
| 5 | [OpenSew-2](https://github.com/MarcelloMorettoni/opensew-2/tree/86b432238464d88e3d2c5e1cf3fbf693f1e51722) Clothing Design addon | Blender pattern authoring, jacket construction, sewing/draping and weight transfer workflows; promising if manual pattern transfer is a bottleneck. | GPLv3 root, addon metadata and documentation inspected. Upstream describes testing with Blender 5.2; minimum metadata is not compatibility proof for 4.3.2. Separate external referral only; review addon and bundled asset rights and get separate runtime approval. Not installed/run. |
| 6 | [UniRig](https://github.com/VAST-AI-Research/UniRig/tree/6793c6640ff01c8fb389f3993434124bb43d2933), successor [SkinTokens / TokenRig](https://github.com/VAST-AI-Research/SkinTokens/tree/273b691d35989d71cd17ff2895fdc735097b92d1) | Candidate for reducing manual skeleton and skin-weight effort on *already suitable* original meshes. Does not produce anatomical face topology or a tailored outfit; generated rig needs human DCC correction and independently fitted clothing. | MIT roots; README/dependency files inspected. UniRig documents released skeleton and skinning checkpoints; full paper-result checkpoints differ. SkinTokens documents at least 14 GB NVIDIA GPU memory, CUDA >=12.1, models and PyTorch dependencies. Separate exact checkpoint and dependency license/provenance review required (training sources include third-party datasets); no GPU available for this diagnostic. Neither executed; no cloud upload. |
| 7 | [MediaPipe Face Landmarker](https://github.com/google-ai-edge/mediapipe/tree/e06e573c6da2e06f446f6d05897c0666d6e4f907) | Video/image facial landmark and expression capture with 52 blendshape outputs; potential motion-reference and expression validation tool. Does not generate identity geometry or speech-driven animation directly. | Apache-2.0 root, result schema and Python implementation inspected. Isolated research lead; verify exact downloadable model artifact terms and dependencies; no model/runtime activated. |

Specialized human creation and high-quality facial anatomy remain an open gap: a pattern, material, automatic skeleton or capture tool cannot substitute for a convincing expression-ready head. Retain previously recorded specialized character authoring referrals, but exclude any paid/trial/export-blocked route for a hard zero-cost project. No claim that the above is an exhaustive catalogue or that free marketplace garments do not exist.

### Source review anchors

The following exact license blob IDs identify the root license files at the linked pins. They do not license dependencies, model checkpoints, assets or full distributions by inference.

| Source | Root LICENSE blob | Additional inspected paths |
|---|---|---|
| FreeSewing mirror | `953afc189088c61bcbe60aa703b10717f5ab1d86` | README.md, designs/{jaeger,simon}/package.json and src/index.mjs |
| GarmentCode | `c35600839d01ba0f3f37be2d0f8754fa51e07598` | ReadMe.md, setup.cfg, pygarment/garmentcode/{panel,edge,interface}.py |
| OpenSew-2 | `f288702d2fa16d3cdf0035b15a9fcbc552cd88e7` | README.md, clothing_design/{README.md,__init__.py} |
| UniRig | `a20d482774136ee1858d92964e896031598902b4` | README.md, requirements.txt |
| SkinTokens | `484d9bbef8720dc2797444a18c972a4e6245a07e` | README.md, requirements.txt |
| MediaPipe | `0e03e3911e0ac02c72ed527b34efe250f0fb9bef` | mediapipe/tasks/c/vision/face_landmarker/face_landmarker_result.h; mediapipe/tasks/python/vision/face_landmarker.py |

## 2. Native executed qualification: Blender 4.3.2

Two independent factory-startup executions in Linux x86_64 using the already installed Blender executable and original minimal diagnostic geometry. No source/model download, network call, paid dependency, plugin or production runtime added. This tests enabling native operations, not a complete jacket, shirt, human head, facial capture, cloth collision or conversational animation. The fixture is intentionally abstract; do not present it as a visual prototype.

| Check | Result in both corrected runs | Scope |
|---|---|---|
| Two pattern panels sewn using native cloth sewing springs | PASS, initial mean gap 0.120000 m -> 0.016483 m at frame 40 (86.26% reduction) | Partial seam closing, pinned outer edges, zero gravity, collisions disabled; not weld/drape/full garment acceptance |
| Independent sleeve mesh weight transfer | PASS, 144 vertices, maximum copied-weight and normalization errors both 0 | Synthetic matching geometry with nearest-vertex transfer; not arbitrary topology or garment fitting |
| Two-bone sleeve pose | PASS, max motion 0.705270 m, min paired-vertex separation 0.037575 m | Separation is not collision detection |
| GLB skeletal and morph animation encoding | PASS, 2 skinned mesh nodes, joint and weight attributes, rotation/translation/scale and morph-weight channels | Uncompressed original 33,032-byte GLB |
| Fresh GLB import and motion after explicit clip binding | PASS, skeletal motion 0.705270 m, morph 1.0 at frame 12 | Independent clips; default facial clip inactive (value 0.0), explicit imported shape-key action binding required |

**Negative evidence:** initial uncorrected reimport failed the morph activation assertion; the GLB contained the weights channel but the imported shape-key action was on a muted NLA track with no active action. The reproducer now intentionally binds the imported morph action and checks the evaluated result. An importer/player may not activate all clips by default. Verify intended simultaneous skeletal/facial playback at the target runtime, not just file structure or loaded action counts. Both corrected executions returned exit 0 and produced identical receipts and GLB SHA-256; initial uncorrected execution returned 1. Blender reported absent optional Draco library, so no Draco compression tested.

Reproduce only using an already authorized Blender binary with a new disposable output path:

```sh
blender -b --factory-startup --python-exit-code 1 --python tests/reproduce_character_checks.py -- /tmp/gbd-character-check-1
blender -b --factory-startup --python-exit-code 1 --python tests/reproduce_character_checks.py -- /tmp/gbd-character-check-2
```

The [original diagnostic](../tests/reproduce_character_checks.py) is opt-in, not a production pipeline or automatically discovered unittest. [Machine-readable receipt](evidence/character-tool-qualification.json) includes exit statuses, script and output hashes, exact measurements and the initial negative observation. Generated assets stay disposable; no GLB or third-party assets are published.

## 3. Next experiment, in practical order

1. Independently clear and inspect the ready-made free garment candidates; reject inaccurate style, unresolved rights or unsuitable topology early. Use authentic separate authored geometry where available. If it does not match, obtain exact approved FreeSewing pattern release/scopes and generate tailored sport-coat and button-up patterns for a legally cleared original character. Represent collar, lapels, sleeves, plackets and buttons as real layered geometry. Fit/drape in independently authorized Blender and check actual contact/cloth intersections across posed views.
2. Apply cleared woven PBR materials (match approved color/roughness) and compare front/three-quarter/profile/back/close-up plus representative seated and arm poses. Preserve the approved head/identity checkpoint and request explicit visual acceptance. Do not sink time into full animation if the outfit or anatomy fails.
3. After visual acceptance, qualify independent garment/body weights and shoulder/elbow/neck deformation, credible eyes/mouth, expressions, gaze and synchronized authorized speech; consider UniRig/SkinTokens only if manual rigging is the actual bottleneck and exact model/compute/rights are cleared. Use MediaPipe only for a clearly defined capture/validation task, not as a substitute for a rig or speech driver.
4. Export the approved asset and validate skeleton, separate garment weights, morph timings, actions, materials and groom fidelity in the actual candidate engine. Explicitly bind required clips; capture interactive and visual evidence. Compare performance at accepted quality. No architecture selection is implied by this reference qualification.

No purchases or activation approvals are requested by this report. No changes to manifest, locks, components, MCP configurations, engine starters, production pipelines or beneficiary projects. Qortara native CLI/local inspection unavailable and hosted capabilities returned registration-closed; governed lifecycle gate equivalence NOT_RUN, no gate recorded or independent principal asserted. This is ordinary authorized qualification work, not release/architecture admission.

## Follow-up executed pattern-to-garment investigation

[FreeSewing / Blender wardrobe qualification](FREESEWING_WARDROBE_QUALIFICATION.md): official FreeSewing 5.0.0 produced repeat-identical actual patterns; 19 selected planar seam-bearing pieces transferred correctly. Actual layered fit and pose acceptance failed, so neither the failed fitting adapter nor the external tool is admitted or activated in the toolkit. Preserve feature freeze and independent-project boundary.

## Follow-up physical sewing and seam-collapse qualification

[OpenSew-2 / GarmentCode qualification](OPENSEW_GARMENTCODE_QUALIFICATION.md) executes actual upstream sewing rather than another procedural shell. OpenSew-2 produced separately sewn, rig-bound layers but failed body/layer fit and pose visual acceptance. GarmentCode produced a valid seam-collapsed T-shirt initialization, while the tested lapel pattern remained self-intersecting and the separate simulation runtime was not run. Neither tool is admitted or activated; preserve the feature freeze, zero-cost policy and independent-project boundary.


## Current disposition: asset-first recovery and staged fitting (2027-01-01)

**Preferred next delivery route:** discover and adapt an independently authorized, authentic authored asset before attempting another garment generation experiment. Use the [asset-first production sequence](CHARACTER_PRODUCTION.md#asset-first-production-discover-adapt-qualify). Prioritize existing editable garments that already have the required collar, placket, buttons, lapels, sleeve/armhole construction and material maps; a candidate is not a qualified asset until exact rights, actual bytes, zero-cost export, fit and visual evidence pass. Preserve the accepted identity and body/rig, fit one component at a time, then layer and inspect static poses. Preserve high-quality masters, defer performance optimization and stop at Gate V before full animation.

| Route | Current status | Appropriate next use |
|---|---|---|
| Licensed ready-made authored garment + already authorized DCC | Preferred investigation; actual adaptation acceptance **NOT_RUN** in this reference repository | Inspect, fit, and qualify an original or independently cleared asset with complete provenance and zero incremental cost. |
| FreeSewing + Blender | Pattern creation and planar transfer **PASS**; layered fit and posed acceptance **FAIL** | Use if sourcing/adaptation leaves a specific custom-pattern gap; real panel-to-seam assembly and physical fit remain unqualified. |
| OpenSew-2 | Separate isolated trial demonstrated real stitch/weld/layer and rig operations; visual and static-pose fit **FAIL** on tested fixture; official avatar/runtime compatibility **BLOCKED** | Research only when actual cloth construction/fitting is required; compatible cleared fixture and bounded execution still needed. GPL external-only. |
| GarmentCode | T-shirt seam-collapse initialization **PASS**; tested lapel serialized pattern intersection **FAIL**; custom simulator **NOT_RUN** | Research structured patterns and real seam topology, not production drape. |

The separate qualification runs do not establish production wardrobe interoperability or actual fit of a marketplace asset. Keep prior reports and negative evidence intact. This methodological revision admits no source, adds no catalogue connector or acquisition feature, authorizes no installation, changes no runtime, and contains no consuming-project asset or implementation. Zero-cost constraints and all existing holds remain unchanged.
