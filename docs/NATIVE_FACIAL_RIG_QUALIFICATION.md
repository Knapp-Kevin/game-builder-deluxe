# Native facial rig and authored eyelid corrective qualification

January 1, 2027 | **isolated authoring diagnostic, not production or component admission**

## Objective and candidate screening

The earlier [facial/seated composition study](FACIAL_SEATED_COMPOSITION_QUALIFICATION.md) passed timed composition but failed all four dense held-out blink peaks. This lane tests a different class of original, independently reusable public reference character: an authored film-quality face rig with native lid controls and pose-specific sculpts, rather than inventing closures on a stock game mesh. The selected reference is [Blender Studio Einar v1](https://studio.blender.org/characters/einar/v1/), an explicitly free CC BY character release; credit: **Einar Rig (CC-BY) Blender Foundation | studio.blender.org**. Einar has a mechanical arm, beard and stylized/realistic film-oriented design, not an executive/clean-shaven production human. It is a facial rig reference, not an approved target character. Other leads: Ara / humanoid-maker (do not infer production quality from blendshape coverage; exact source/licensing review and execution remain pending); Rocketbox-derived variants do not establish a new higher-fidelity baseline. Unverified extracted proprietary-head assets and fee/terms-uncertain routes are not admitted.

## Provenance and execution

- Prior authorized public Einar v1 archive reused without further expenditure. Archive SHA-256 `3cbb5a1dd9ffd3ca39edab420a83ea7f7db337b435a78ef27a0c87ff3e6977f7`; Blender file SHA-256 `1c6663da0a2e9d6822978467c244e9186edc76083bae2414e02f9e695e711f7b`. Archive inspected for traversal, links and unexpected file types; 70 entries; only blend/texture files. No source or textures are included in this repository.
- Existing Blender 4.3.2, CPU, 4 threads; launch `blender -b --disable-autoexec -t 4 einar_release_v1.blend -P qualify.py`. Original file opened with embedded cloudrig and generation scripts disabled, no execution of bundled custom Python and no saved source edits. Native action constraints and simple arithmetic drivers evaluated. Six restricted camera helper driver evaluations and geometry attribute/compatibility warnings were observed; no attempt to bypass protections. Render simplification caused unrelated shoulder corrective/surface binding warnings; those prevent full-body validation.
- Evaluated original native head mesh (4,596 vertices; 9,044 triangles at provided viewport level), original separate eye meshes, 799-bone main rig, 65 non-basis head shape keys; named upper/lower blink, squint, combination, jaw and lip shapes. Driver targets were inspected and the native pose library sampled; the static wink test was constructed from the original closed-pose control values on each side, not recreated mesh deformation.
- Metric: BVH head and eye triangle geometry; 45 x 45 orthographic rays per eye for each of five yaw angles (-35, -20, 0, 20, 35 degrees), count ocular first hits not occluded by head skin (50-micrometer comparison tolerance). Actual on-eye rays 13,438 for each bilateral case. Cornea, eyelashes, material alpha, render displacement and dynamic subframe continuity are not measured; this is not a screenshot-only claim and not proof of final render appearance.

## Observed neutral and expression cases

| Native action / test | Visible ocular hits L / R across five yaws | Disposition |
|---|---:|---|
| Default | 894 / 1093 | Positive control |
| Eyes closed | 0 / 0 | Static closure PASS, 10 eye/view checks |
| Squint | 489 / 610 | Native expression activation |
| Content | 566 / 751 | Smile and squint activations measured |
| Scared | 1975 / 2003 | Jaw and eye opening activation measured |
| Compressed1 | 0 / 4 | Residual ocular visibility; not fully closed |
| Independent left wink | 0 / 1070 | Closed left; right remains open |
| Independent right wink | 894 / 0 | Closed right; left remains open |
| Closed, blink/squint corrective keys muted | 0 / 0 | Same coarse static closure; no proof corrective sculpts improve metric |

**Native driver defect:** `D_Blink_Lower.R` and `D_Blink_Lower.L` both read `Blink.L` LOCAL_SPACE LOC_Y (`var/-0.006`). Left-only wink activates both lower keys at 0.9983; right-only wink leaves both lower keys at zero, although the right upper key activates at 0.98644. The opposite eye remains open but loses 23 visible samples in the left wink (1093 -> 1070). No upstream modification or public communication. Preserve original as control and correct only a disposable derived asset in a later bounded experiment; verify mirrored activation plus independent gaze and all held-out eye poses, including the compressed expression. Distinguish this definite wiring defect from unproven anatomical causes of tiny leaks.

**Acceptance:** static native bilateral closure and one-sided closure pass the bounded geometric check. Native expression controls demonstrably drive shape keys; quality of expressions, eye contact, speech coarticulation, dense blink trajectories, seated body composition on this rig, garment fit, engine export and runtime performance are not qualified. No inference that Einar is a drop-in replacement for the prior seated rig; retargeting would be separate. Muting blink keys did not change static closure at this resolution, so causal correction benefits require topology/strain and render-level tests, not just endpoint occlusion. Keep owner visual, animation and portability gates intact.

## Render spot checks

Observed an actual neutral and closed-pose Cycles CPU render at 512 square, 12 samples, no denoising, simplified subdivisions (max 1); unsupported render-only head nodes disabled to bound the check. Grain is severe and material/lighting appearance cannot be validly accepted from these previews. The beard and knit cap additionally limit lip/hair assessment. Neither the high-fidelity asset claim nor a production appearance claim is proven by these stills; the rig geometry measurements above are the substantive evidence. Close-up visual acceptance at appropriate subdivision and render quality is still NOT_RUN.

## Next independent qualification lanes

1. Character: native per-side corrective wiring repair on a copy; measure shape activation and eye/lid contact at rendered subdivision; blink trajectories at multiple gaze targets, real authorized offline utterances, visually accepted mouth interior and transitions; then compose with contact-qualified seated body and only subsequently test interchange.
2. **Environment production** (owner explicitly requested retention): independent zero-cost asset-first scene lane. Inventory suitable verified permissively licensed room, modular geometry, chairs/table and props; evaluate actual acquired assets and material maps, consistent meter scale, UVs, PBR, lighting and camera composition. Build a generic original meeting/assembly room fixture independent of any beneficiary project: floor/seat height and geometry, seated support/foot reach/contact, hand/table reach, collision/occlusion, chair/table clearance, multi-character sightlines and framing. Review appearance before optimization; then actual import/export, material retention, ray/camera behavior and runtime comparison at matched scene quality and intended target sizes. No automatic asset acquisition, new integration, engine selection or feature implementation. Record original and adapted sources, exact per-asset grants, attribution, hashes, visual packet, collisions and independent acceptance gates. Use cleared neutral reference characters and no project-specific assets.

## Governance

Research and qualification only. No source/runtime admission, dependency changes, engine selection, external communications, production feature work or project coupling. Cost $0 incremental. Existing freeze and license allowlist unchanged. Read canonical governance at baseline `58acab2d124ebaba13abcd965a35c581a751b749`. Native Qortara CLI absent; hosted capability call returned 403 registration-closed; aggregate and hosted evaluation NOT_RUN, no lifecycle record/seal or protected operation. The machine receipt is diagnostic evidence, not a governance gate or release.
