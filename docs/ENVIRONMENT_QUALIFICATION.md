# Independent environmental production qualification

January 1, 2027 | **$0.00 incremental · research-only · no production architecture selection**

## Objective

Extend isolated character/contact research to real authored environmental assets, including scene-scale furniture, seating, hand reach, room materials, lighting, camera composition and static mesh interchange. The neutral fixture is original and independent of any beneficiary project. It is not a production boardroom or an accepted game. Use source discovery and adaptation first; generate only unmet architecture geometry.

## Asset intake and provenance

The [Poly Haven](https://polyhaven.com/) catalogue provides CC0 assets under its [asset license](https://polyhaven.com/license). Its [API terms](https://polyhaven.com/our-api) separately require a named User-Agent and credit for live API integration; this experiment used bounded direct metadata/download requests, no live binding, no API credits. No paid downloads, login, package installation or publisher scripts.

| Actual asset | Creator and source | Scope |
|---|---|---|
| [Dining Chair 02](https://polyhaven.com/a/dining_chair_02) | James Ray Cock, CC0 | 1K glTF with color/ARM/GL normal; 22,013 triangles, two instances |
| [Wooden Table 02](https://polyhaven.com/a/wooden_table_02) | Serhii Khromov, CC0 | 1K glTF with maps; 196 triangles |
| [Wood Floor](https://polyhaven.com/a/wood_floor) | Dimitrios Savva, CC0 | 1K color/ARM/GL normal, UV tile at publisher 1.7 m width |
| [Potted Plant 04](https://polyhaven.com/a/potted_plant_04) | James Ray Cock, CC0 | 1K glTF with maps; 8,929 triangles |
| [Studio Small 03](https://polyhaven.com/a/studio_small_03) | Greg Zaal, CC0 | Prior verified 1K HDRI, Blender render only |

18 new files (5,134,667 bytes) matched publisher size and MD5; local SHA-256, exact URLs and artifact identities recorded in [machine receipt](evidence/environment-qualification.json). Three glTFs' buffer and image references closed locally; no required extensions or external URIs; no upstream executable code, native blend project, hooks, installation or protected artifact investigation. Manual metadata/asset-only screening; optional preflight scanner not run, no claim of certified safety. Existing previously cleared Microsoft Rocketbox MIT reference and Quaternius CC0 Standard animation reused independently; no new admission or changed source licenses. Give upstream credit even where not required.

## Measured physical fit

Existing Blender 4.3.2 replayed the previous exact fixed seated lower-body retarget from [motion qualification](REALISTIC_HUMANOID_MOTION_QUALIFICATION.md) and prior stationary-contact evidence. Imported actual furniture rather than diagnostic boxes. Chair bounds 0.434 × 0.576 × 0.973 m at source scale, top measured around 0.43–0.455 m; table dimensions 1.134 × 0.706 × 0.800 m. Native chair uniform scale 1.0, translated relative to the fixed body; bottom shifted -1.285 mm to floor. Sweep of 125 geometrically eligible chair candidates; fixed selected chair position; table sweep of 23 positions. Objective: minimize intersecting surface-triangle pairs, preserve posterior near-contact, then improve hand reach. No pose masking or furniture collision deletion.

| Gate | Observed |
|---|---|
| Seated idle and talking | 9 samples each (18 total, discrete integer samples); actual evaluated skin versus chair/table triangle BVHs |
| Chair/table collision | 0 observed surface-intersection pairs across all 18 samples in each of the two real furniture meshes |
| Posterior contact | 12 vertices within 10 mm above upward-facing seat; minimum observed gap 0.251 mm at each sampled pose |
| Feet | Minimum sampled sole heights approximately 1.000 mm on both feet |
| Table reach | Closest observed hand-to-table mesh distance 63.90 mm; no intentional palm support established; NOT QUALIFIED |
| Opposed seats | One sampled static posed mesh duplicated with 180-degree rotation; zero body-pair surface pairs; head-center distance 1.239 m; unobstructed environment line between head reference points |
| Camera | Two wide camera views both head reference points inside frame, no occlusion by environment or other body; contact detail deliberately crops heads. |

Boundaries: surface intersection is not a closed-volume penetration guarantee; temporal samples are not continuous swept contact. No full sit-to-stand, rehearsal with distinct people, stable hand support, gaze, speech or new facial animation acceptance. The duplicate actor is a neutral diagnostic, not an approved likeness. The first camera projection read stale transforms; the independent verifier updated the dependency graph before projection and measured actual mesh head points. Corrected values in receipt supersede original camera calculation; render evidence retained unchanged.

## Actual environment and portability

Original 4.6 × 4.8 × 2.8 m room shell, three walls, open front/ceiling, millwork, acoustic panels and window framework. Real authored chairs/table/plant and PBR wood floor with sRGB base color and non-color normal/packed roughness/metal data. Three independently positioned area lights plus the prior HDRI. Blender Cycles CPU rendered two wide opposing views and one seated-contact close view (800×512, 24 samples, no denoiser). Actual images inspected: clear furniture silhouettes, wood flooring and seat contact; noise, generic lighting, neutral duplicated stock actor, and dark exterior void visible in reverse view because of open front. Glass is an opaque proxy; no actual exterior view or physical glass simulation. **Visual quality and room completeness remain unaccepted.**

Static selected environment meshes exported to GLB (5,218,388 bytes, SHA-256 recorded), independent Blender reimport and Godot 4.8 stable headless editor import / scene instantiation: **28 mesh objects, 54,641 triangles, 10 materials, 12 texture resources**. All 28 object triangle-count/world-bounds signatures matched on Blender reimport to 0.1 mm rounded coordinates; all UV layers present; Godot 28/28 mesh surfaces retained vertex UVs, 12 decoded texture resources. Asset image resources embedded, no external URI. Imported scene only; no physics, actual GPU render, playable input, benchmark or production acceptance. GLB does not include reference people, rig/actions, light/HDRI/camera state or game collision/behavior. No engine selection.

## Next bounded work

1. Close front/ceiling or design intentional architectural opening, complete window/exterior and improve lighting/material visual consistency. Approve actual visual appearance before any performance budget.
2. Fit larger meeting-room layout for multiple distinct independently cleared character rigs; test deliberate palm/table support, reach, collision over full clips and entry/exit; preserve the seated contact result and do not hide intersecting geometry.
3. Introduce project-neutral camera, lighting and collision portability fixtures, compare actual rendered imports in the authorized engines using matched scene/asset/lighting and device budgets; retain independent visual and dynamic motion gates. No production selection until approved appearance, animation and interaction evidence converge.

## Governance and evidence

Research-only isolated scratch fixture and evidence; no publisher geometry or native scene, code, dependencies or runtime integrations admitted into toolkit. Documentation and machine receipt only. Baseline `fbd54b22976fe374d543c8ca453582bf271ba34a`; existing AGENTS/GOVERNANCE/SECURITY and architecture owner register read; Qortara CLI absent, hosted capability 403 registration-closed; aggregate and hosted governance evaluation NOT_RUN, no lifecycle seal or protected act. Feature freeze and downstream independence preserved. No CI requested; no architecture decision.

## Additional realistic furniture and material qualification

See [realistic meeting-room asset intake](BOARDROOM_ASSET_QUALIFICATION.md) for seven actual portable assets, three higher-fidelity furnishing/lighting candidates, separate notebook variants, two PBR surfaces, and a static chair-fit sweep and independent GLB reimport. Compressed catalogue assets remain held when native importer compatibility fails; acquisition-prohibited responses are stopped, not bypassed. Full conference-table, room, multi-character animation and target-renderer acceptance remain outstanding.
