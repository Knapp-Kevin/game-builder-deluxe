# Character production: from visual identity to interactive delivery

**Status:** reference workflow and research/qualification priorities only (2027-01-01). This is not a feature, installed integration, source admission, or successful end-to-end character qualification. The repository remains frozen for feature development and runtime expansion. Build and test an original character in a separate project; keep its assets, likeness references, licenses, credentials, scene, scripts and evidence outside this reference repository.

## 1. Define the character and constraints

Record the intended style (realistic, stylized, or otherwise), reference views, distinctive identity, expressive range, wardrobe, body proportions, poses, interaction scenario, target hardware and accessibility requirements. Record a hard cost ceiling including software, subscriptions, asset licenses, API credits, compute and exports; a zero-cost brief excludes paid or credit-consuming dependencies and trial-only routes that prevent the required deliverable. Record source rights for images, likenesses, voices, meshes, materials and motion. A single portrait cannot reveal unseen geometry; label inferred views and never substitute an invented scan for a verified reference.

## 2. Select authoring routes by deliverable, not engine preference

Compare three routes where applicable:

| Route | Appropriate use | Reject or defer when |
|---|---|---|
| Source and adapt existing assets | Correct garment construction, existing deformable rigs, licensed motion, textures and established asset quality | License, cost, provenance, anatomical fit, export eligibility or quality cannot be established |
| Generative geometry and texture | Original mesh proposals, props, rough identity surfaces and material exploration | A textured surface lacks animation-ready anatomy, clean topology or reliable alternate views |
| Specialized character authoring | Human facial topology, expression-ready rigs, hair and clothing systems; stylized rigs where appropriate | Required output, license, platform, hardware or export cannot be qualified within the brief |

Use the [capability crosswalk](CAPABILITY_COVERAGE.md) and [external referral guide](EXTERNAL_REFERRALS.md); a pinned source is not an installed capability. The authoring DCC or evaluation renderer may differ from the production engine. Where appearance or animation is the deciding constraint, compare small independent authoring prototypes before committing to the shipping engine. For other games, follow the normal single-target starter workflow. After selection, use one registered production target unless the project separately approves another architecture.

Check the exact local tools, version, GPU/memory, dependencies, accounts, model weights, export restrictions and runtime authorization before promising execution. Keep alternatives isolated; do not label a reused asset or inspected upstream source as a newly executed generation pipeline. Prefer original or granted asset material; do not obtain unauthorized copies, bypass export restrictions or infer a license from a marketplace listing, model card or root source license.

### Asset sourcing and wardrobe

Search the project's already-authorized local inventory, publisher libraries and legitimate free/open asset repositories before building a garment from scratch. The route must match the budget and rights requirements; a free download is not automatically a permissive asset or free commercial distribution. Record exact source URL, version, author, controlling asset grant/terms, attribution, dependency rights, permitted modifications, engine/export restrictions, AI/data-processing restrictions and acquisition cost. Respect the project's approval boundaries and do not send private references or restricted assets to an external service.

Select garments for the intended silhouette and level of detail. For realistic apparel, inspect actual garment geometry: independently modeled layers where needed, collars and lapels, seams, fabric thickness, plackets/buttons, UVs, normal/roughness and skinning. Use existing, properly licensed authored geometry where it satisfies the brief. Fit and transfer weights with a separately authorized DCC (e.g. Blender); alternatively author using a genuine pattern/cloth workflow. Avoid proxy surfaces or primitive shells presented as finished apparel. Preserve reusable garment sources, fitting parameters and material variants in the project, not in this registry.

## 3. Gate V: visual acceptance before expensive work

Assemble the character with the intended wardrobe and material system. Compare candidates under equivalent framing, viewpoint, camera distance/focal length and neutral lighting; then inspect representative in-scene lighting. Capture front, both three-quarter views, both profiles, rear, close-up and relevant posed views. When using a reference, show a direct side-by-side and prior accepted iteration. Inspect the actual model from multiple angles, not only a producer-selected promotional render.

For realistic characters, confirm continuous credible anatomy, separate eyes and deformation-ready eyelid/lip topology with a usable mouth interior, teeth/tongue where visible or required, appropriate hairline/groom and material consistency. Inspect garment fit at neckline, shoulders, chest and joints, intersections and open seams. For stylized characters use the defined art direction and functional topology rather than imposing photorealism. Check a representative pose early for gross intersections and deformability, but do not claim deformation acceptance from a static mesh.

**Pass:** designated project reviewer explicitly accepts the intended identity/style, geometry and wardrobe; capture exact source/asset revision and the reviewed visual packet. Iteration acceptance is scoped to the actual observed quality, not the engine or tool as a whole. A pipeline that cannot produce the required visual quality fails this gate even if its frame timing is excellent. Record the rejection and targeted next experiment; preserve the prior accepted checkpoint. Stop before full rigging, long animation renders, compression or performance tuning until this gate is met.

## 4. Gate A: deformable character and animation

After Gate V, verify the intended skeleton/rest pose, skin weights, facial joints/morphs, independent eye gaze, expression range, lips/jaw and mouth interior, hair and clothing bindings. Check representative static poses and motion through the expected range (including shoulder/arm/elbow, neck and seated/locomotion poses as appropriate), against the accepted character geometry. Look for stretching, clipping, gaps, popping, twisted joints, material loss and unstable transitions. Validate motion retargeting with mapped and mismatched axes, scale/rest pose conventions and loop boundaries; use a known source and compare reference and target motion when available.

Qualify a real scenario, not just a bone count or selected still: representative idle, movement, state transitions, character-specific gestures, facial expression, gaze and speech if required. For speech, use the project's actual authorized voice and audio; measure synchronization of audio playback and facial motion across an utterance, pauses, interruption/cancellation, recovery and transitions. A substitute voice or amplitude-only jaw fallback must be explicitly marked as a diagnostic; it cannot satisfy a named speech-quality gate. Include accessible controls and reduced-motion behavior as specified. Record animation video with audio and a live interactive demonstration, and retain the editable rig and clip/state sources. Human review of animation remains distinct from automated assertions.

**Pass:** the accepted quality persists in motion; the interactive behavior and required speech synchronization are verified. Mark missing dependencies or missing modalities as blocked or not run, rather than passing them because the editor or asset loaded.

## 5. Gate P: portability, runtime quality and performance

Where architecture remains undecided, compare export/import paths using the *same approved character*, motions, scene/camera and target cases. Preserve skeleton mapping, mesh weights, morphs, texture/normal conventions, lighting/material behavior, groom representation, cloth behavior and animation/event timing. Formats such as FBX, glTF/GLB and engine-native packages do not guarantee feature parity. Test reload/import in the actual target and record explicit conversions, lost features and acceptable fallbacks; reject visually degraded output even if it imports successfully. Compare approved candidate(s) at equivalent quality, record separate startup, frame-time distribution, CPU/GPU/memory, target-device interaction, idle/reduced-motion and failure recovery. Optimize with before/after visual and functional evidence; do not reduce quality simply to satisfy an arbitrary triangle budget.

**Pass:** project-specific visual, animation, portability, behavior and performance gates all have supporting evidence; choose the production engine on that basis. A fast diagnostic mesh, successful metadata check or headless smoke is not a production character or renderer pass.

## 6. Handoff and reusable learning

For each candidate preserve an exact project/asset revision, authoring source and editable scene, asset provenance and rights manifest, pinned tools/dependencies/versions, actual commands/configuration and seed where applicable, output hashes, review images/motion video, interactive reproducer and receipts with environment, passed/failed/blocked/not-run gates. Include actionable access instructions for large private artifacts instead of inaccessible local paths alone. Distinguish publisher capability claims, source references, actual executed diagnostics and accepted project delivery; capture negative evidence and the next corrective action. No auto-promotion of dependencies, rights, security or source admission from results.

Keep the originating project independent. Return generally reusable methods, verified tool-specific defects, and capability gaps only; use original synthetic or independently cleared fixtures for future reference tests. Do not publish the project's characters, private references, screenshots, voices, code, assets, project links or artifacts in this toolkit. The [readiness guide](ACTIVE_BUILD_READINESS.md) describes broader playable vertical-slice and delivery requirements, which remain independently applicable.

## Research and qualification queue

See [character gaps in the capability crosswalk](CAPABILITY_COVERAGE.md#character-production-capability-gaps) and the [research matrix](../RESEARCH_MATRIX.md#character-production-research-leads). Prioritize an original, legally cleared, appropriately scoped example of mouth/eye articulation, independently skinned garments and a real animation-plus-export handoff; source references and earlier diagnostic cube/two-bone tests do not qualify these outcomes. These are proposed investigations, not authority to acquire assets, activate models/MCP, install tools, expand the manifest or implement product features.

See the [zero-cost character tool qualification](CHARACTER_TOOL_QUALIFICATION.md) for ranked pattern, asset, material, rig and expression-capture leads and the executed native seam/skin/morph handoff diagnostics. These checks do not replace Gates V, A or P; explicitly bind and verify simultaneous imported clips.
