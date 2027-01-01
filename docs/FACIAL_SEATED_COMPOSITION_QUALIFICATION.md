# Eyelid, coarticulation and seated facial/body composition qualification

**2027-01-01 · isolated diagnostic follow-up; partial acceptance.** Base GBD main `7884d3c0a95a170c3cde9585c76bd3a322f9939c`. Previous [facial animation](FACIAL_ANIMATION_QUALIFICATION.md) and [coupled seated contact](COUPLED_CONTACT_QUALIFICATION.md) results remain intact. USD 0 incremental third-party spend; existing Blender 4.3.2, native Flite 2.2 CMU US RMS voice, FFmpeg 7.1.6, stock material maps and source animation data. No new package, asset purchase, network inference, production feature, dependency, engine or consumer integration. All nine original Rocketbox files rehashed against prior [provenance](evidence/realistic-humanoid-motion-qualification.json), all matched. Original FBX SHA-256 `c39987e44c031674946c2a6929abceb99b21ef3322023bbf2e31bd1705e8a130` at Microsoft Rocketbox pin `0943055db6ec570bcef9f2c8b41c9e5467c808f9`, [MIT notice](https://github.com/microsoft/Microsoft-Rocketbox/blob/0943055db6ec570bcef9f2c8b41c9e5467c808f9/LICENSE.md). Quaternius UAL free Standard root-motion file SHA-256 `be684571ed655a1b892c2c07e6e2aeca053b606c442d34004adaf1d944090d01`, CC0 attributed [upstream](https://quaternius.itch.io/universal-animation-library). Native stock 3,925-vertex, 7,435-triangle, 80-bone target; 28 facial bones; diagnostic corrective shape keys added in memory, not source asset modifications. The first run of the combined harness failed due to a missing variable alias; corrected replay completed. 

## 1. Eyelid remediation: stronger tests defeat apparent success

The earlier five optical patch rays per eye did not cover the sclera. Fitted spheres on actual eye vertices (radii about 18.03 mm, max fit residual 0.173 mm); swept the original lid skin around those arcs using normalized upper/lower native influences, preserving topology, original eye surfaces and weights. No mask, hidden eyeball, material substitutions in actual acceptance renders, or eye deletion. Two bounded candidate sweeps (20 + 42), optimizing sampled first-hit eye visibility and local displacement/strain, then rim overlap and strain. Correctives are fixture-specific, not a generic eyelid solution.

| Test | Old translated lids | First arc candidate | Refined arc candidate |
|---|---:|---:|---:|
| Coarse grid (475 rays/eye/view, three views) center full blink visible hits | 9 | 0 | 0 on neutral search only |
| Five-view held-out validation (1,505 rays/eye/view, +/-35, +/-20, 0 degrees) center full blink visible hits | 30 | not run | 24 |
| Left gaze full blink, held-out test | 26 | not run | 26 |
| Right gaze full blink, held-out test | 30 | not run | 17 |
| Near gaze full blink, held-out test | 29 | not run | 19 |
| Center full blink max lid-influenced edge-length ratio (rest=1) | 4.902 | 5.609 (coarse run) | 2.941 |
| Center full blink signed left/right landmark gap | prior -0.401/+0.189 mm (neutral head, no gaze) | -2.137/-1.670 mm | -1.215/-0.775 mm |

The refined solution reduces max elongation but retains high local strain, overlap, and visible residual eye surface. The refined validation used an independently spaced denser grid with extra angles, and the actual skinned result, not just the unskinned search shape. It proves coarse zero-hit is insufficient. Original-texture closed-eye renders still show unnatural pale closure surfaces and seams. Eye-polygon-only magenta diagnostic material rendered on the same geometry independently confirms narrow exposed eye slivers; open positive control showed pink eye surfaces. Restore original materials immediately after diagnostic render; no diagnostic material in combined animation. The visual gate remains **FAIL**, not appropriate for production or reuse as an accepted corrective. Sphere-informed arc displacement is not complete lid/eye collision detection or a contact solver. No continuous collision, signed full-surface clearance, lid self-contact, anatomical closure, or natural eyelid visual acceptance. A licensed character with genuinely authored eyelid shapes and lid-contact behavior is preferable to heavily straining low-poly stock topology; keep denser tests and negative/positive controls.

## 2. Context-sensitive coarticulation: executed mechanical improvement

Same offline Flite generated first WAV and exact segment relation (5.425 s, 53 segments, SHA-256 `a354d37bfb69a6cd85cb933c2722edb927be9a04441a5e056b13dd5b40722537`). Independently synthesized original second utterance, kept out of choice of blending rule: “We will approve the revised plan. Please move forward with both teams.” (4.730 s, 48 segments, SHA-256 `c41bb83dddc4284bc07fb0357eb75e610c53880576c1af6091fa4033bf03c0c1`). Same 10 viseme mapping, sample schedule, original skin, no acoustic alignment, audio from same TTS segment source. Baseline is linear <=25 ms per side; candidate continuous quintic blending over asymmetric windows, up to 75 ms anticipatory rounding, up to 52 ms other transitions/release, 35 ms post-boundary window entering a bilabial, each side capped at 43% of corresponding segment duration. This preserves segment centers (closest 120 Hz sample, not perceptual lip synchronization). 652 and 569 actual skinned-vertex samples per method; head-local central lip and corner coordinates; finite differences over 120 Hz sampled mesh, magnitude distribution over four landmarks. 

| Gate | First utterance linear -> quintic | Second utterance linear -> quintic |
|---|---:|---:|
| P95 velocity mm/s | 162.620 -> 150.948 | 156.100 -> 154.970 |
| P95 acceleration mm/s² | 9,330.326 -> 7,296.53 | 11,665.9 -> 8,086.86 |
| Max acceleration mm/s² | 42,379.086 -> 21,667.081 | 71,872.49 -> 27,787.098 |
| P95 jerk mm/s³ | 1,397,213 -> 579,262 (-58.54%) | 1,759,516 -> 726,579 (-58.71%) |
| Max jerk mm/s³ | 5,085,490 -> 2,545,055 | 13,017,376 -> 3,844,288 |
| Segment center class | 53/53 both | 48/48 both |
| Bilabial center aperture <=2 mm | 4/4 both | 6/6 both |
| Pause center aperture <=2 mm | 4/4 both | 3/3 both |

**PASS (mechanical comparison only)**: both P95 acceleration/jerk improved, all sampled center classes and closure checks retained, measured near-center geometric error <=0.004 mm for candidate; no negative center lip gap sampled. Context-specific anticipation observed in rounding control before rounded segments at chosen sample times, but semantic classes are calculated from the same timestamp schedule and do not constitute independent audio recognition. Not a natural-speech approval; mouth naturalness, independent audio alignment, phoneme-specific teeth/tongue, facial strain outside central tracked landmarks, and perceptual review remain NOT_RUN or unqualified. The original stock mouth shape limitations remain. No live interruption timing or voice production qualified.

## 3. Combined stationary seated speech: executed on the same native rig and original seat

Replayed the previously qualified exact selected seat fit and 8 locked leg bones/pelvis only during seated conversation; retained both source clips' upper-body motion and the original 0.6 s quintic local-quaternion bridge approach. Compose facial bone matrices in actual moving head's space, leaving all nonfacial bones from body evaluation exactly unchanged; convert scripted fixation to world, then to rest-head coordinates for gaze calculation. Same original mesh now evaluated with the refined but **failed** lid correctives in memory. Intentional diagnostic use of a nonaccepted lid candidate here does not promote it. Actual body sequence: seated idle 0.6s, bridge 0.6s, speaking 5.425s (single original 2.933 s talking clip stretched by factor 1.8494 to speech duration), return bridge 0.6s, idle 0.6s, total 7.825 s. No walking or sit/stand entry/exit. Body and audio/face use a shared scripted clock.

| Measurement (471 actual 60 Hz frames including endpoint, 326 speaking) | Result |
|---|---:|
| Seat support min vertices within 10 mm | 3 |
| Seat gap range | 4.4973–4.4974 mm |
| Max penetrating seat slab vertices / exact triangle-box intersections at sampled frames | 0 / 0 |
| Sole min/max height | 0.9996 / 1.0002 mm |
| Max sole XY drift | 0.00057 mm |
| Max body joint step | 7.401° / 27.290 mm |
| Nonface bone translation difference from standalone base (every sample) | 0.000 mm |
| Nonface skin vertex difference (body-only control every 15 samples plus endpoint) | 0.000 mm |
| Left / right wrist travel during speech | 141.489 / 78.178 mm |
| Gaze geometric max targeting error | 0.03635° |
| Speech segment centers / bilabial center closures | 53/53 / 4/4 |
| Max segment-center time quantization | 8.028 ms (60 Hz) |
| Four sampled full blink peaks (idle plus 3 during speech) exposed eye hits (all 5 validation angles) | 18, 24, 20, 14: FAIL |

Fixed-seat contact **PASS (bounded diagnostic)** under existing 3-support-point, <=10 mm gap/drift, no slab penetration/triangle intersection, <=5 mm sole height limits. The joint-step figures are at 60 Hz; do not compare them directly with prior 30 Hz step values as an improvement. A single talking clip is retimed to speech (deliberate slowing, not gesture semantics); hand trajectory not independently validated as expressive. This does not waive earlier failed entry/exit tests, qualify continuous collision or physics, or make the stock face realistic. Combined animation composition **PASS (mechanical)**: timings, nonface isolation, original body contact, eye targeting, facial motion all exercised concurrently, not assembled independent screenshots. Natural blinking/visual appearance **FAIL**. Low-sample CPU visuals confirm actual body/head animation but are noisy, stock model hair/cloth/mouth and pale lid surface remain. Actual 94-frame 12 fps 320×320 H.264/AAC preview decoded successfully. Cross-correlation of the decoded speech and exact source waveform measured the intended 19,200 sample (1.2 s at 16 kHz) offset, normalized correlation 0.999894 within the bounded +/-32 sample search. The preview is offline, no live engine, export/reimport or production pipeline qualification.

## Reusable disposition and holds

Use fixture-specific calibrated face channels composited in head-local space over body, with independent gaze targets, mouth transitions and lid controls. Require non-face invariance and original body contact tests on combined sample sequence, not independent pass claims. Use separate closure visibility/strain/visual checks, dense held-out ray angles, and contact-aware eyelid authorship on an approved realistic face. Prefer authored corrective blendshapes over more procedural attempts on visibly inadequate stock geometry. Next: real high-fidelity legally cleared face, individually accepted visual/eyelid rig, natural coarticulation and audio/gesture behavior review, seated composition, then actual export/import/playback with loss and performance qualification. No architecture, source/tool admission, runtime activation, feature change or consumer project dependency. 

Full timestamped receipts and owner-only reproduction package include raw results, scripts, source hashes, original synthetic audio/timelines, both corrective diagnostics, renders and preview. [Compact machine receipt](evidence/facial-seated-composition-qualification.json). Qortara CLI unavailable; previous hosted registration-closed; protected checks NOT_RUN. No protected action or governance approval asserted. Documentation/evidence only.
