# FreeSewing / Blender layered wardrobe qualification

**2027-01-01 | Disposition: PARTIAL; actual wardrobe acceptance FAIL.** FreeSewing real pattern drafting and Blender planar mesh transfer passed. Two original pattern-guided layered garment fitting trials did not meet the visual or intersection gate. This is negative evidence about the attempted fitting adapter, not a claim that Blender's native sewing or FreeSewing cannot produce a suitable outfit. Feature freeze intact; no production activation, source admissions, manifest, component, lock, engine or downstream project changes. No expenditure, private assets or third-party source committed.

## Bounded executable acquisition and provenance

The separately authorized, disposable qualification staged twenty exact official npm archives (FreeSewing 5.0.0 design/core/plugins and exact dependencies) using registry integrity digests and verified SHA-256, safe extraction, no lifecycle/install scripts or global installation, no cloud upload or paid service. Primary release revision [ba91677315c88feb13b13821127ebbdcdde939be](https://codeberg.org/freesewing/freesewing/commit/ba91677315c88feb13b13821127ebbdcdde939be): release "FreeSewing 5"; root [LICENSE](https://codeberg.org/freesewing/freesewing/src/commit/ba91677315c88feb13b13821127ebbdcdde939be/LICENSE) MIT, SHA-256 851be3d2517b5f17640e0ce8b1eba36c3c2a699c104d3789cb50ab081fbcb212. npm package metadata for the design and core reports this gitHead. Other package metadata identifies MIT, including legacy hooks 0.3.2 (README and manifest), bezier-js 6.1.4 (README and manifest), and lodash 4.18.1 (package LICENSE). These observations establish the scoped private run; they are not exhaustive downstream license/security or source admission review. The exact registry archive ledger with digest, declared dependency versions and origin is recorded in [receipt](evidence/freesewing-wardrobe-qualification.json).

Two undeclared imports in official 5.0.0 package manifests blocked first module load: config imported by plugin-annotations and plugin-transform imported by core-plugins. Both were resolved using the exact 5.0.0 official packages and checked before use. Do not treat npm package metadata alone as proof of a complete dependency closure. No upstream issue or communication submitted.

Environment: Node v24.24.0 and existing Blender 4.3.2, Linux x86_64. Native Qortara not available; hosted capabilities returned registration-closed, no governed gate or release recorded.

## Gate results

| Gate | Result | Evidence |
|---|---|---|
| Actual FreeSewing draft | PASS bounded | Jaeger sport coat and Simon open-collar-capable button-down shirt using the same original neutral synthetic measurement set; two separate executions, byte-identical SVG and JSON per design. 25/17 total drafted part objects including construction internals; 23/14 seam-bearing objects, not unique physical cut pieces. |
| Transfer of real flat pattern geometry | PASS bounded | 19 selected actual seam contours (11 Jaeger, 8 Simon) sampled from cubic Beziers, converted into independent closed planar Blender meshes, triangle area compared to polygon area; max relative area error 1.8442634e-7. All 19 passed; seam pairing, draping and assembly not yet executed on these actual panels. |
| Actual layered 3D garment | FAIL | Original independent shirt, jacket and neutral body meshes, authored fit, collars, notch lapel pieces, placket, pockets, buttons, sleeves, original woven material shading and normalized rig weights; not a physically sewn flat-pattern garment. First iteration was rejected; second retained unacceptable malformed lapels/collar boundaries, a noticeably synthetic silhouette, center-front seam artifacts and loss of true physical cloth fitting. |
| Pose deformation | FAIL | Actual Blender BVH overlap-pair counts remain nonzero across neutral, gesture and stressed poses; normalized weights alone do not qualify fit. No approved production character or speech/engine claim. |
| Render | PASS execution only | Final front, three-quarter, rear and gesturing renders produced in Cycles; omitted optional denoiser (unavailable in this Blender build). Render output is evidence of failure, not a production deliverable. |

## Measurements

| Pose (nominal rig rotations) | Initial body/shirt | Initial shirt/jacket | Initial jacket/body | Revised body/shirt | Revised shirt/jacket | Revised jacket/body |
|---|---:|---:|---:|---:|---:|---:|
| Neutral (0°, 0°) | 1429 | 5995 | 1606 | 898 | 2690 | 1084 |
| Gesture (18°, 38°) | 1424 | 5967 | 1571 | 896 | 2675 | 1088 |
| Stress (32°, 62°) | 1418 | 5803 | 1557 | 888 | 2688 | 1086 |

The revised correspondence-based fit reduced neutral shirt/jacket overlap-pair candidates by 55.13%; it still fails. Counts are native evaluated mesh polygon-pair overlaps, not unique defects, severity/depth, or a guarantee of complete collision detection; accessories were not included in the counts and need independent validation. Corrected candidate independent shirt and jacket each had 5,595 base vertices, 42,914 evaluated vertices, 42,520 evaluated polygons and maximum skin-weight normalization error below 5e-8. Procedural fabric shading represents approximate weave/bump/roughness, not a measured textile or validated portable PBR maps.

The rejected 3D approach is important: source patterns informed shape dimensions and some seam placement, but the actual fit adapter used nested continuous authored torso/sleeve surfaces rather than sewing the real flat pieces. That shortcut did not qualify. Do not iterate on proxy shells or use shrinkwrap to hide poor fit. Do not promote the failed prototype merely because it renders or has valid weights.

## Reproduce the passed parts

In a separately authorized new external directory, stage the **exact** official archives listed in the receipt and check integrity before running; resolve both undeclared imports, do not execute package lifecycle scripts. Copy the two original opt-in reproducers into that directory (not the production starter); execute with installed Node and Blender. The first writes JSON/SVG to the current working directory, the second locates those JSON files adjacent to itself. Use only original or explicitly cleared body measurements.

```sh
node reproduce_freesewing_draft.mjs
blender -b --factory-startup --python-exit-code 1 --python qualify_freesewing_flat_panels.py
```

See [draft script](../tests/reproduce_freesewing_draft.mjs) and [flat-panel script](../tests/qualify_freesewing_flat_panels.py). Generated meshes and SVGs remain in the independent qualification workspace; the rejected fitting experiment is intentionally not integrated into the toolkit. The [receipt](evidence/freesewing-wardrobe-qualification.json) preserves exact hashes, detailed panel checks, acquisition metadata and both failed fitting runs. No cost, no consuming application dependency.

## Decision and next required evidence

1. **Retain FreeSewing** as a demonstrated pattern-generation and planar geometry handoff route. Do not describe it as a 3D clothing generator.
2. **Do not accept the tested fit adapter.** The next experiment must assemble actual seam-bearing meshes by matching seam pairs, adding sufficient interior tessellation, checking stitch length/ease, positioning correctly around an original measurement-matched body, and performing real cloth collision and draping with a separate under-layer. Investigate an independently authorized purpose-built pattern sewing tool if native Blender requires excessive manual placement; retain its exact asset/source terms. A real authored wardrobe with correct style and rights is an alternative.
3. Qualify shirt alone, blazer alone, then both layers on the actual target form with true collars/facing/lapels, seams/plackets, independent weights and inclusive intersection checks (body/shirt, shirt/blazer, collar/facing and accessories) in neutral, shoulder/elbow and seated poses. Include inside/outside mesh overlays, multiple views, visible fabric quality and editable fitting sources. Require explicit visual acceptance before full character animation or architecture selection.
4. Preserve both failure observations, maintain zero-cost boundary and keep the feature freeze. No source count change or lifecycle gate pass.

