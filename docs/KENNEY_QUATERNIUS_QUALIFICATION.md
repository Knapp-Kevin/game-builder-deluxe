# Zero-cost coordinated 2D assets and skeletal animation qualification

**2027-01-01 · isolated external data qualification only.** Follow-up to the [zero-cost library assessment](ZERO_COST_ASSET_LIBRARY_QUALIFICATION.md), baseline `cde7bc8015604cf355be73adbe1a32b20db9b172`. USD 0 actual spend, no subscriptions, payment, account registration, metered API, package installation, new tool bindings, engine adoption or runtime activation in this repository.

## Acquisition and rights

All three archives were obtained via public publisher-controlled free download UX after selecting the no-donation route; the two Kenney static download attempts returned HTTP 403, so the legitimate UI flow was used. Archive CRCs, bounded path/size checks, no links/traversal/encryption, and in-archive CC0-1.0 notices checked. Local SHA-256 values below are acquisition pins, not purported publisher signatures. Extracted only PNG, OGG, GLB and license/readme data needed for the tests; did not execute or open vendor project, URL shortcut or FBX files. No proprietary asset or paid edition acquired.

| Publisher and free tier | Exact file | Bytes | Local SHA-256 |
|---|---|---:|---|
| [Kenney Pixel Platformer 1.2](https://kenney-assets.itch.io/pixel-platformer) | kenney_pixel-platformer.zip | 260,312 | `d01a196dbe3cc964e00d83ba3b987df62f332dc9260c9f941b4fbcc9047130f4` |
| [Kenney Interface Sounds 1.0](https://kenney.nl/assets/interface-sounds) | kenney_interface-sounds.zip | 834,536 | `f2193d072726d6758a5f7871b2dcc54dcce0d5c35c6f0a62f92549b327c81232` |
| [Quaternius Universal Animation Library Standard](https://quaternius.itch.io/universal-animation-library) | Universal Animation Library[Standard].zip | 15,904,933 | `cc73fc4e495b82958207316596317a3f40b9fa38065bde1027937452da537724` |

License for the observed pack files: [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). Kenney and Quaternius credited as creators. Standard only; the paid Pro/Source tiers were not obtained. An attempt to acquire separate [Universal Base Characters Standard](https://quaternius.itch.io/universal-base-characters) timed out; no target pack bytes or acceptance claimed. The retarget target was instead independently authored in the isolated qualification directory.

## Kenney — coordinated 2D and UI audio: bounded PASS

Pillow decoded 240 PNGs in the pack (231 individual tiles, six atlas variants plus three other images). Exact alpha and visible RGB compared to every row-major corresponding tile, independently for packed and one-pixel-gutter atlases.

| Set | Count | Tile dimensions | Packed / guttered dimensions | Individual-to-atlas matches |
|---|---:|---|---|---:|
| Terrain | 180 | 18×18 | 360×162 / 379×170 | 180/180 each |
| Background | 24 | 24×24 | 192×72 / 199×74 | 24/24 each |
| Characters | 27 | 24×24 | 216×72 / 224×74 | 27/27 each |

Results: 462 comparisons across both atlas variants passed. 154 terrain and all 27 character tiles had fully transparent pixels. Do not assume all tiles are 24×24, and do not count six atlas images as additional standalone sprites. Godot 4.8 imported the packed terrain atlas and individual 18×18 tile; a native image-region comparison returned zero mismatches. Actual character sprites advanced through a three-frame original diagnostic `AnimatedSprite2D` sequence. This sequence is an engine-playback smoke, not an authored animation or full platformer game.

FFmpeg 7.1.6 successfully decoded all 100 44.1 kHz mono/stereo Ogg Vorbis interface effects; converted to 48 kHz mono signed 16-bit PCM for signal inspection (durations 0.007125–1.941021 s). The initial unattenuated conversion exposed 13 saturated samples across 10 effects. Repeating all 100 with −3 dB gain before conversion produced zero saturated samples, max absolute output 26,303/32,768. An actual source OGG imported and started/finished through Godot's AudioStreamPlayer at −3 dB. Headless dummy audio output only: no listening review, device output, mixing against gameplay, or loop/cue acceptance. No music fetched.

## Quaternius — skeletal source playback and independent retarget: bounded PASS

The free Standard archive actually contains two portable GLBs (in-place and root-motion) and two FBXs plus license and setup information. Both GLBs contained one skin, 65 joints and the same 43 named animation clips (not 86 distinct motion designs or the advertised paid-tier catalogue). Source GLB headers and resource URI closure checked. Existing native Godot 4.8 imported both files and advanced every clip at 16 playback increments, inspecting bone global poses. Both walk variants passed cycle wrapping. In-place walk net root displacement 0 m vs root-motion walk 1.30 m; root motion variant not retargeted to the diagnostic target in this round.

### Independent target and algorithm

Blender 4.3.2 with disabled auto-execution loaded the source data only, constructed an original stylized articulated robot and a separately authored 23-joint humanoid rig (explicit bone positions, new names, changed segment lengths, −13°/+17° bone roll, 22 weighted groups). Mesh: 7,104 vertices, 14,080 triangles, one skinned target mesh. Some source hand/finger/leaf nodes intentionally not mapped; no facial features, soft cloth, blendshape or finger qualification. This is a rigid-segment diagnostic character with skinned articulation, not a realistic human or production rig.

Nine clips were sampled and baked from the actual source motions:

- Idle, walk, jog, standing talking, interaction.
- Sit entry, seated idle, seated talking, sit exit.

Retargeting composes source armature-space orientation delta relative to source rest orientation with each original target rest orientation. It preserves target segment offsets, with source translation offset adaptation only on root/pelvis. Quaternion hemisphere continuity and linear baked key interpolation are explicit. 411 source-frame samples across nine clips; maximum measured target-vs-computed pose orientation discrepancy 0.06853°, max joint position discrepancy 0.000001 m. This verifies the bake math against its own intended transform, not artistic motion accuracy or source/target IK equivalence.

The initial NLA export had one leading 24 fps frame and sampled fractional endpoints at integer frames. Removed that padding and explicitly aligned nine GLB input time arrays to exact source clip durations. The correction mutated only 1,081 bytes in the binary animation time accessor ranges, preserving mesh/skin and rotation/translation output bytes. Original GLB and corrected hash recorded in receipt; editable Blender master retains the baked motion. Godot normally strips `_Loop` from animation names and establishes loop mode; the first harness incorrectly expected the source names, then was corrected and repeated. No engine failure concealed.

**Post-correction PASS:** all nine target clips imported and showed nonzero representative joint motion in Godot, both source variants and the target passed walk-cycle wrapping, and all nine target durations matched the source to less than 1 microsecond. See [machine-readable receipt](evidence/kenney-quaternius-qualification.json) for actual import, playback, loop outcomes and duration parity. Original engine baselines and final output hashes recorded. The headless native playback test advances real AnimationPlayer instances and checks actual skeleton pose and wrapping; it is not a rendered interactive game or hardware benchmark.

### Visual limits

A 104-frame, 12 fps, 8.667-second silent Blender motion preview includes four completed clip render segments (walk, standing talk, sit entry, seated talk); the preview render timed out during sit-exit, so the incomplete segment was excluded. All nine clips including sit-exit passed native playback. Five inspected Cycles stills show the actual diagnostic target in idle, walk, jog, standing talk and seated talk. The robot is deliberately simple, and visually its feet can float above the stage; no contact solving or chair was provided. Seated poses are not evidence of seat contact. Finger dynamics, soft-skin quality, hand/prop/seat contact, foot sliding, collision, motion blending, correct lip-sync, artistic appearance and other runtime engines remain unqualified. Cycles denoiser was unavailable on this build; low-sample noisy test renders were made with denoising disabled. Do not use renderer speed to substitute for a visual owner gate.

## Practical referrals and next acceptance

- Use Kenney as a preferred first discovery route when coherent free 2D platformer tiles, characters or UI FX satisfy the brief. Preserve actual grid, gutter, alpha, audio gain and asset hash metadata; make project-specific animation/state mappings and verify in the consuming engine.
- Use Quaternius free Standard as a high-priority stock-motion discovery route. Standing/seated speech gestures, locomotion, interaction and transitions can be adapted before generating new motion. Use a mapped humanoid rig and distinguish in-place and root-motion; verify exact timing and motion contact, preserve approved finished character identity, then test representative game-specific animation and engine output. Do not imply facial/voice animation is supplied by skeletal gesture clips.
- Next high-value gap: obtain an actually authored compatible free character from the official channel; test soft-skin and full hand/finger mapping, foot planting, seated contact and an actual transition/crossfade in a representative visual scene. Validate one owner-accepted character before production architecture or animation selection.

No third-party data or diagnostic code added to the Game Builder Deluxe repository; only research and receipt. The external qualification bundle carries permitted CC0 specimens with creator notices. Source counts, runtime manifest, locks, feature freeze and beneficiaries' independence unchanged. Existing Qortara native CLI absent; hosted capabilities returned 403 registration closed; protected equivalent checks NOT_RUN, no lifecycle gate, protected operation, actor or independent review asserted.

Follow-up: [actual stock humanoid contact qualification](REALISTIC_HUMANOID_MOTION_QUALIFICATION.md) demonstrates bounded foot planting and functional hand motion on an independent textured human, while seated support, sit entry/exit and transitions remain failed. No production readiness or runtime admission follows.
