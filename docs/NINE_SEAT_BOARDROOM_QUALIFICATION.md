# Original nine-seat conference-room component qualification
2027-01-01 | $0 incremental | Research-only | Engine-agnostic

## Disposition
Built an original nine-seat table, framed full-height glass partition with an open glazed door, linear architectural fixture meshes, and a complete independent furnished room. Reused previously screened CC0 furniture and material files; no new purchases, downloads, dependencies or runtime admission. Previously blocked catalogue acquisition and compressed-file routes were not retried. Geometry/import pass; Blender visual diagnostics only; target renderer optics, lighting, animated contact, owner art acceptance and frame budget remain open. Feature freeze preserved.

## Geometry and fit
Dimensions in metres, right-handed Blender Z-up. Room nominal 8.6 × 6.8 × 3.15 including corridor; table 4.80 × 1.50, top .800, underside .725 (2 mm cable hatch protrudes). Rounded veneer slab, bronze shadow line, two central pedestal supports, separate cable access. Four chairs per long edge and one end chair, each independently positioned using the previously fitted chair. Six fixed panes and one open door leaf, each a closed manifold 12 mm thick; graphite mullions and nominal 1.005 m doorway opening. A 0.78 m passage proxy had zero observed surface pairs in the open-door pose; not accessibility, building code, swept-door or circulation certification.

| Portable GLB | Mesh instances | Triangles |
|---|---:|---:|
| conference-table | 11 | 7,828 |
| glass-partition | 27 | 3,844 |
| glass-partition-alpha-fallback | 27 | 3,844 |
| architectural-light-fixtures | 20 | 3,760 |
| nine-seat-room | 128 | 254,298 |

All five independently imported into Blender 4.3.2 and Godot 4.8 stable headless, instantiated with identical mesh and triangle counts, UVs on every mesh/surface and bounds matching after axis conversion within 1 mm. Embedded buffers/images; no required extension. This is actual geometry/import, not graphical parity or performance. Nine chairs contribute 178,164 triangles (~70%); optimize/instance/LOD only after art/contact gate. Component GLBs overlap the full room; do not instantiate both whole room and components twice.

One previously cleared neutral seated reference mesh copied nine times for diagnostics, excluded from renders, portable exports and editable scene. Actual evaluated triangle BVHs found zero pairs in all 45 per-seat comparisons (body/table, chair/table, body/own chair, body/partition, chair/partition) and cross-body, cross-chair and other-body/chair comparisons. Same static pose, surface-only overlap; not continuous intersection, closed-volume containment, individual body-type fit or dynamic physical contact. No transfer, gesture or intentional hand support qualified.

## Glazing and lighting portability
- Primary glass: glTF KHR_materials_transmission factor 1 and KHR_materials_volume thickness .012, closed 12 mm shell, roughness .075, IOR default 1.5; no required extension. Blender roundtrip retained transmission 1. Godot imported it with transparency=0, refraction disabled, alpha=1: **NOT OPTICALLY PORTABLE AS-IS** in tested import. This is a material-mapping finding, not a GPU visual test.
- Separate alpha BLEND fallback alpha .13 retained its alpha and nonzero transparency mode in Godot and alpha in Blender. Candidate for nonphysical preview; substitute it for the primary partition, never stack identical panes. No refraction, depth-sort, reflection, double-layer opacity or GPU acceptance implied. Prefer renderer-native physical material on existing glass geometry.
- Ten architectural strips (four table, three corridor, three south wash), each housing plus diffuser, and two native reference fill area lights. Portable fixture geometry and emissive diffuser passed import; Godot emission enabled. Lighting manifest carries positions, aims, rectangle sizes, colors and Blender reference power, not universal lumens/lux. Native area lights deliberately not transferred in GLB. Recreate/calibrate local lights; emission is not equivalent illumination. No photometric/code compliance claim.
- Initial CPU render failed because the installed Cycles distribution lacks denoising; rerun without denoising. Grain, bright table finish and prominent fill reflection are limitations. Diagnostic images are not portfolio-grade. Controls use same camera, exposure and fill, hiding panes only for glass-off and disabling ten architectural lights plus diffuser emission for light-off.
- Renderer test: Blender CPU only. Godot headless import/instantiation; Godot, Unreal, Unity and Three.js GPU optics, native lights, runtime and frame performance NOT TESTED.

## Provenance and reproduction
Previously qualified CC0 [Poly Haven](https://polyhaven.com/license) assets: [Black Walnut Veneer 02](https://polyhaven.com/a/black_walnut_veneer_02) (Jenelle van Heerden), [White Plaster 02](https://polyhaven.com/a/white_plaster_02) (Rob Tuytel), [Wood Floor](https://polyhaven.com/a/wood_floor) (Dimitrios Savva), [Modern Wooden Cabinet](https://polyhaven.com/a/modern_wooden_cabinet) (Patrik Pangerl), [Potted Plant 04](https://polyhaven.com/a/potted_plant_04) (James Ray Cock), [Binder Notebook](https://polyhaven.com/a/binder_notebook) (DaDrood). [Mint Executive Leather Office Chair](https://mint.gg/free-3d-models/executive-leather-office-chair), per-asset CC0 fitted derivative. Previously cleared Microsoft Rocketbox MIT neutral diagnostic used only for measurements; not distributed. Manual static asset-only checks; optional scanner NOT_RUN. No vendor code.

Editable packed boardroom-editable.blend works independently; use component GLBs or the full-room GLB. The geometry, lighting, independent Blender/Godot, cross-check receipts, actual PNGs and logs hold evidence. See the [machine receipt](evidence/nine-seat-boardroom-qualification.json) for aggregate and detailed results. The separate 34-entry evidence archive is 32,421,101 bytes, SHA-256 15a08e698f58cf4a731ed6c6184ce6b7cde10ce88d368c58a2b8c0bb9dcd2014. No asset binary is added to the toolkit repository. build.py rebuilds using earlier independent boardroom-assets-qual and environment-qual trees (not bundled; exact prior artifacts hashed in geometry receipt). Run Blender 4.3.2 in isolation with reviewed scripts, then render.py to remove diagnostics and generate packed authoring master and previews; reimport.py verifies Blender exports. For Godot copy GLBs into supplied godot-test project, import headless, run qualify.gd, copy emitted receipt into results, then check.py with Python NumPy/Pillow. No prior packages needed for direct model use. Local paths in raw receipts are not production dependencies.


## Actual paired render evidence
Six images completed. Through-glass versus panes hidden: 0.5734 versus 0.5818 mean display luma, 0.7809 Pearson luma correlation. Room remains legible, but hazy from .075 roughness and strong fill reflection; not accepted as final clear glass. Architectural lights on versus ten lights and diffuser emission off: 0.5749 versus 0.3042 mean display luma (1.890×) with fill/exposure unchanged. This demonstrates visibly effective illumination at the chosen settings, not calibrated lux. CPU Monte Carlo noise remains. See exact controls and hashes in qualification-summary.json.

Reopened packed authoring master: 128 mesh objects, 12 lights, no actor, armature or unpacked file images. Three original CC0 cabinet actions (one exported clip in full-room GLB) retained; no character animation or skin, cabinet door motion untested. An overly broad first assertion required zero actions, then was refined to distinguish these existing cabinet actions from diagnostic human data. No source geometry or cabinet actions altered for that check.

## Governance
Baseline 4cbad3f407ef0f525b9a21ca5daaa902c6c08f5b. Qortara CLI not found; hosted capability registration closed (403); governance checks NOT_RUN, no lifecycle seal or protected operation. Documentation/evidence only, no code, dependency, activation, release, architecture decision, CI request or private-project changes.

## Follow-on nine seated humanoid rehearsal
See [nine seated humanoid qualification](NINE_SEATED_HUMANOID_QUALIFICATION.md) and [machine receipt](evidence/nine-seated-humanoid-qualification.json). Sampled contact and nine-rig portable playback passed; direct gaze occlusion and overly rapid head transitions remain unresolved. Research-only; no runtime admission.
