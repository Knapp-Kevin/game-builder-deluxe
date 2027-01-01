# Coupled seated contact and transition follow-up

**2027-01-01 · external diagnostic qualification; feature freeze and runtime holds unchanged.** Follow-up to [realistic humanoid motion qualification](REALISTIC_HUMANOID_MOTION_QUALIFICATION.md) at exact base `ba5b9c54b3474aa3168a7cdc95f804dfe75e70d5`. USD 0 incremental spend; same already-installed Blender 4.3.2 CPU runtime, original Rocketbox Business_Male_01 (MIT, copyright Microsoft 2020) and Quaternius UAL Standard root-motion (CC0). All nine target source files reverified from original provenance; exact FBX/source animation hashes, rest mesh, 80-bone rig, 52 mappings, 30 finger joints, seven source clips/418 samples, and original stool position/height/width/depth held fixed. No assets or runtime code admitted. No consumer-specific references.

## Method

Pass 3 tested 21 sagittal pelvic offsets/pitches, stable knee-plane regularization, simultaneous actual sole and posterior contact, and endpoint-matched quintic local-quaternion bridges without removing original clip frames. The selected static 30 mm forward shift increased near-seat posterior vertices from one to seven. The lift-only obstacle avoidance failed: up to 350 mm correction created a large measured discontinuity, and vertex-only contact hid triangle intersections. The initial rendered stills are retained; the rejected sequence video was stopped deliberately, not reported as a completed preview.

Pass 4 scored 140 pose candidates (35 pitch/sagittal-offset combinations and four small height refinements) against both the original vertex tests and exact sampled triangle/cushion-volume intersection. Selected fit: pitch -8°, sagittal translation -30.00 mm, vertical translation 8.05 mm, sampled static pose triangle intersections 0. The dynamic correction tried bounded forward and small vertical offsets, preserved raw foot targets blended toward the seated anchors and checked collision rather than arbitrarily raising the body. Upper-body motion was retained. Endpoint interpolation re-applied foot constraints without translating the pelvis a second time. No change to furniture geometry or source mesh.

For each pose, triangulated evaluated actual mesh is clipped against all six halfspaces of the fixed 70 mm cushion box, with top tolerance 3 mm. Bounding-box pruning precedes polygon clipping. Five synthetic regression checks passed, including a triangle spanning the box with all vertices outside, fully inside, above, overlapping bounding boxes with no intersection and side crossing. This improves on vertex-only overlap, but is a sampled surface-intersection test, not swept-volume detection, physics-force validation, back/armrest or chair-leg contact. Half-frame local pose interpolation samples probe between integer frames, not all intermediate times. Preserve previous numeric gates: drift ≤10 mm, absolute sole height ≤5 mm, seat gap ≤10 mm, ≥3 contact vertices within 10 mm, zero slab vertices below tolerance and now zero intersecting triangles; ≤15° and ≤150 mm per 30 fps step, floor ≥−5 mm. Thresholds remain engineering diagnostics, not an owner-approved production rubric.

## Actual results

| Metric | Prior refined pass | Pass 3: coupled/lift | Pass 4: collision-scored/ bounded | Pass 4 disposition |
|---|---:|---:|---:|---|
| Selected sole drift / height | <0.001 / 1.001 mm | 0.001 mm / 1.000 mm | 0.001 mm / 1.000 mm | **PASS (bounded)** |
| Static seat support / penetrating slab vertices / intersecting triangles | 1 / 0 / not run | 7 / 0 / 6 | 2 / 0 / 0 | **FAIL** |
| Sit entry/exit maximum slab vertices / intersecting triangles | 10 / not run | 87 / 184 | 8 / 26 | **FAIL** |
| Seven seam bridges maximum world joint step (rotation / translation) | 36.20° / 154.51 mm | 13.03° / 370.3 mm | 13.03° / 84.6 mm | **FAIL** |
| Complete walk sequence maximum step | not run | 18.39° / 139.4 mm | 18.39° / 139.4 mm | **FAIL** |
| Complete sit sequence maximum step | not run | 48.08° / 370.3 mm | 48.08° / 90.3 mm | **FAIL** |
| Sit half-frame worst slab vertices / intersecting triangles | not run | 86 / 179 | 8 / 26 | Diagnostic only |

Pass 4 static seat gap range 4.361–4.514 mm; bridge longest 0.600 s, added time (relative to concatenating untrimmed clips) 0.600 s walk / 1.533 s sit. Whole walk 211 poses and 210 interpolated samples; whole sit 410 poses and 409 interpolated samples. Full sequence minimum floor 0.999 mm walk / 1.000 mm sit; half-frame minimum -0.324 mm walk / 0.660 mm sit. Functional finger/hand motion retained (minimum 9 moving finger joints, 78.1 mm wrist travel, 67.5 mm local mesh movement). See [machine receipt](evidence/coupled-contact-qualification.json) for per-clip and seam evidence, angular worst steps and bounded adjustments.

## Pass 5: fixed seated base, animated upper body

For an executive-style seated conversational state, repeat the exact successful static candidate's original iterative fitting path and preserve its pelvis and 8 lower-body bones for idle and seated conversation. Preserve source relative upper-body poses; the original source **lower-body motion is intentionally suppressed only in seated idle/talk**. This is an alternative state-specific animation strategy, not a full sit/stand solution. The base is fixed, not the entire human, and gestures continue. The previous full transition results remain unchanged.

| Clip | Original + half-frame samples | Min support vertices | Max slab vertices / intersecting triangles | Sole drift | Contact gate |
|---|---:|---:|---:|---:|---|
| Sitting_Idle_Loop | 51 + 50 | 3 | 0 / 0 | 0.000 mm | PASS (bounded) |
| Sitting_Talking_Loop | 89 + 88 | 3 | 0 / 0 | 0.000 mm | PASS (bounded) |

The direct 0.6 s seated idle-to-talking bridge: 37 sampled poses including half frames, minimum 3 support vertices, maximum 0 slab vertices and 0 triangle intersections, maximum 13.02° / 54.5 mm step, **PASS (bounded)**. Stance limits are unchanged. This pass does not assess the entry/exit or walking sequence; retain their earlier failures. The talking clip retained 11/15 moving left/right finger joints and 142.0/78.3 mm wrist travel respectively. Hand and finger joint activity is measured separately, not hand self-collision or skinning naturalness. The initial stationary harness stopped after measuring both clips because the angle helper was missing; a corrected rerun reproduced both clip passes and completed the bridge and two rendered stills. All final stills were visually inspected; the stock game model is noisy in the low-sample CPU render and retains dated hair/cloth, not production art. No new video is qualified. A state-specific rigid pelvis is not a biomechanics or physical contact-force claim.

## Practical disposition

The exact seat geometry and same stock avatar prevent a false pass from moving furniture or hiding body geometry. Whole-sequence tests are stricter than seam-only tests; improvement in one metric is not proof of natural continuous movement. Independent human visual acceptance, continuous collision, natural acceleration/jerk, contact force, full-cycle foot lock, hand/prop collision, chair legs/back, target-engine playback and export, and higher-fidelity avatar appearance remain NOT RUN. Use the stock asset fixture as a reusable test, never as production identity proof. The fixed lower-body seated-conversation state is qualified on this particular static fixture, and may reduce the problem when independent avatars primarily converse while seated. The appropriate next step for locomotion and sit entry/exit is a trajectory-level constrained optimizer or established contact-aware animation tool; optimize smoothness and collision jointly rather than selecting independent per-frame candidates or repeated vertical avoidance. No rendering architecture or runtime admission.

Governance: root agent instructions, governance/security, architecture index and owner register/scoped page read at base. Optional config absent; native CLI unavailable, hosted capabilities 403 registration-closed; equivalent protected checks NOT_RUN. No protected action, lifecycle record, independent actor or architecture approval asserted. Evidence and documentation only. 
