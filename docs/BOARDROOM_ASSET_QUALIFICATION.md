# Realistic meeting-room asset intake qualification

2027-01-01 | **$0.00 incremental · research only · engine agnostic**

This supplements the [environment qualification](ENVIRONMENT_QUALIFICATION.md) with higher-fidelity independent catalogue assets. Only documentation and a machine receipt enter the toolkit. No private project, production scene, software runtime, generator, vendor plugin, dependency or API binding is admitted.

## Rights, acquisition and source identity

- [Poly Haven](https://polyhaven.com/license): CC0 authored models and PBR textures. The [official API](https://polyhaven.com/our-api) supplies public metadata and downloads; use identified User-Agent, bounded requests and credit. Six assets, 30 files, **14,339,221 bytes** verified against publisher size and MD5; SHA-256 recorded locally. All glTF buffer/image references resolved locally, no required extensions. 
- [Mint Executive Leather Office Chair](https://mint.gg/free-3d-models/executive-leather-office-chair): publisher explicitly dedicates this individual generated-model asset and its textures to CC0. Existing public GLB, not a new generation, account or paid-credit operation. Exact published size **1,354,832 bytes**, local SHA-256 (no publisher hash observed); no external URI or required glTF extension. Visual quality and scale must be checked, not inferred from marketing.
- [tevy Office Chair](https://tevy.dev/models/office-chair) and [Meeting Room](https://tevy.dev/models/meeting-room): CC0 versioned files. Office chair v1 LOD0/1/2 and meeting room v2 LOD0 acquired with matching publisher SHA-256 and size. Required EXT_meshopt_compression, KHR_mesh_quantization and KHR_texture_basisu on chair; meeting-room import also fails compression/quantization. Blender 4.3.2 LOD0 chair failed meshopt; Godot 4.8 stable rejected all four files. **HELD for authorized lossless compatible interchange or native decoder qualification**, not rejected for rights or appearance. Do not treat compression or declared triangle counts as a visual pass.
- [Innerscene library](https://www.innerscene.com/tools/library/terms): shortlisted boat-shaped 3600 mm conference table and VECTOR office chair; listings declare creator CC0. The two bounded documented download requests returned GLBs with explicit bulk-download prohibition notice rather than advertised geometry. **STOPPED**; no further acquisition, parsing of mesh payload, circumvention or redistribution. This is an acquisition restriction, not a license finding about original meshes. No geometry qualified.

Manual bounded asset-only metadata checks; optional protection preflight scanner NOT_RUN. No untrusted software executed; no native upstream .blend opened. Cited per-asset terms are distinct from toolkit software source allowlist. Give upstream credit even when not required.

## Actual visual and portable geometry checks

Imported actual files in Blender 4.3.2, rendered 420 × 360 Cycles CPU studio previews (16 samples), independently reimported embedded-image GLBs, then imported and instantiated the seven GLBs in Godot 4.8 stable headless. **7/7** passed mesh/triangle/UV/material intake: triangle count matches across both import stages, Blender bounds roundtrip within 1 mm, every Godot surface has vertex UVs, three texture resources per GLB, zero required export extensions or external image/buffer URIs. This is not a graphical engine parity or performance pass.

| Asset and credit | Triangles | Dimensions (m, Blender X/Y/Z) | Disposition |
|---|---:|---|---|
| [Modern Wooden Cabinet](https://polyhaven.com/a/modern_wooden_cabinet), Patrik Pangerl | 24,976 | 2.44 × 0.52 × 0.68 | Preferred credenza; three actual mesh parts incl. separate doors; door motion not tested |
| [Modern Ceiling Lamp 01](https://polyhaven.com/a/modern_ceiling_lamp_01), James Ray Cock | 5,602 | 0.432 × 0.432 × 0.952 | Preferred pendant detail, three materials; provide real scene light separately, not photometric fixture qualification |
| [Modern Coffee Table 01](https://polyhaven.com/a/modern_coffee_table_01), Amin | 4,504 | 0.60 × 1.202 × 0.39 | Reception/side table only; too low/short for conference seating |
| [Binder Notebook](https://polyhaven.com/a/binder_notebook), DaDrood | 18,077 | 0.584 × 0.20 × 0.025 (both variants together) | Open/closed desk props separately; aged leather finish |
| [Black Walnut Veneer 02](https://polyhaven.com/a/black_walnut_veneer_02), Jenelle van Heerden | 107,390 sample sphere | 1.001 each axis | PBR surface for table and millwork; sphere is diagnostic-only, use original maps on low-cost geometry |
| [White Plaster 02](https://polyhaven.com/a/white_plaster_02), Rob Tuytel | 107,390 sample sphere | ~1 each axis | PBR wall finish; sphere is diagnostic-only |
| [Executive Leather Office Chair](https://mint.gg/free-3d-models/executive-leather-office-chair), Mint | 19,796 | 1.213 × 1.185 × 1.902 as delivered | Credible black upholstered silhouette; generated mesh with baked/mottled arm supports, oversized as delivered, static single mesh; geometry and neutral static fit pass, final art and animated seating not accepted |

The actual contact sheet shows credible source geometry for cabinet, pendant, coffee table, notebook and surface samples. Walnut appears light under the test lighting; do not claim a specific calibrated finish. Chair's polished hardware/arm support appearance should be checked in scene lighting. Neither the title "realistic" nor a single render confers final art acceptance.

## Chair sizing and static physical fit

Unscaled Mint chair origin is not floor-aligned. A height-normalization test to 1.14 m (uniform factor 0.599312) rendered central seat heights ~0.525–0.564 m, too high for the existing neutral seated reference. A bounded sweep used the existing independently qualified static clothed seated mesh, 62 spatially selected posterior lower-torso points, and actual triangle BVHs. 11 scales × 17 offsets, 181 geometrically eligible candidates. Selected scale **0.47**, local centered floor-aligned chair **0.5701 × 0.5570 × 0.8940 m**, position relative to diagnostic actor y=0.400 m. Six points 0–10 mm above upward-facing seat; minimum sampled gap **2.210 mm**; zero observed chair/body surface-pair intersections. A fresh derived GLB import independently reproduced **19,796 tris**, exact floor min 0, six points, and zero triangle pairs. Actual preview shows supported seated silhouette but relatively low back and irregular arm supports. Keep original master; fitted copy is a diagnostic alternative, not universal anthropometry or visual approval. No body edits or hidden intersecting chair geometry. This is one pose, surface-only overlap, no volume/swept check, no hand support, no chair articulation or dynamic transfer.

## Recommendation and remaining gap

Prefer the verified Poly Haven furnishings and material maps; consider the Mint chair for a bounded actual character-fit test, not mandatory adoption. For the conference table, reuse suitable independently cleared geometry or produce only the missing custom-scale table structure using the verified veneer material; do not enlarge a coffee table into a conference table or claim the blocked catalogue table was acquired. Complete premium meeting-room table geometry, circulation and nine-seat arrangement are **NOT QUALIFIED**. Actual target-engine seating, illumination, collisions, visual acceptance, texture resolution, LODs and graphical performance still require their own gates. No selection of rendering engine.

Machine receipt: [boardroom-asset-qualification.json](evidence/boardroom-asset-qualification.json). Independently retained payloads, previews and scripts are separate from the repository; no beneficiary assets or credentials. Baseline 5bbb05c4ed46d14a2d48bb4b3143c17313b28d2b. Qortara CLI not found; hosted capabilities 403 registration-closed; governance checks NOT_RUN, no lifecycle record/seal, release, architecture change or protected operation. Docs-only publication preserves feature freeze. No CI requested.

## Follow-up isolated construction

The previously open table and nine-seat static-layout geometry gap has now been experimentally addressed in [nine-seat room qualification](NINE_SEAT_BOARDROOM_QUALIFICATION.md). Actual geometry and headless import checks pass; visual glass/lighting quality and target-engine runtime/contact remain unqualified. This supersedes only the prior geometric gap, not the remaining production gates or freeze.
