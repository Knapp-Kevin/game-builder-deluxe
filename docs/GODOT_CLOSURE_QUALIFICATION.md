# Godot PCK, input/restart and performance qualification

**December 31, 2026** | Previous main `c6db898817c584b442bb79fb51434f6080a98ade` plus the single original starter scene identity correction. Godot 4.8.stable.official.6b1d9928d; Python 3.12.16. [Machine-readable evidence](evidence/godot-closure-qualification.json) includes exact source/pack/entry hashes, input results, raw benchmark samples and measurement environment. [Earlier negative PCK evidence](NORTH_STAR_QUALIFICATION.md) remains historical and is not erased.

## 1. PCK byte identity: bounded failure resolved

Using the previous starter's unassigned node identity as a disposable control, two independent clean exports were functional but different. A read-only inspector of our generated unencrypted standalone PCK v4 verified all eight directory entries and their content digests. **Only the packed scene changed**, at byte offset 498 in the scene's `node_ids` field. Its two generated node identities were 461025736 and 281190131. Four changed scene bytes produced 20 changed pack bytes including the directory digest; the script UID cache and the other seven entry hashes matched. The [Godot 4.8 text-scene loader](https://github.com/godotengine/godot/blob/4.8-stable/scene/resources/resource_format_text.cpp) recognizes explicit node `unique_id` metadata; [the packed-scene implementation](https://github.com/godotengine/godot/blob/4.8-stable/scene/resources/packed_scene.cpp) includes serialized node IDs. This is the exact cause established for this fixture, not a general claim about all Godot exports.

The sole starter change is the original 2D scene root in `templates/2d-top-down/main.tscn`: assign stable `unique_id=1`. The root is the only scene node, so there is no collision. No gameplay script, payload, template project setting, engine binding, or feature changed. No post-export normalization or byte rewriting.

| Gate | Unassigned control | Corrected original 2D starter |
|---|---|---|
| Independent clean data exports | 2/2 completed | 2/2 completed |
| Raw pack bytes | Different hashes, 6,044 bytes each | Same raw bytes, 6,044 bytes each |
| Directory payload verification | 8/8 per pack; one differing scene | 8/8 per pack, all identical |
| Existing Godot launch from separate empty directory | 2/2 PLAYTEST PASS | 2/2 PLAYTEST PASS |

Corrected raw SHA-256 in both independent formal runs (also matched exploratory pair):

```text
447b64b93680063f9ecb1a0ddb5fd56b655a76705433c665065e870bb2584af7
```

Only `main.tscn` differs in the five-file source inventory between control and fix. Of the packed entries, only the scene changed between control and corrected. This resolves the previous **bounded raw PCK reproducibility failure** for this original starter on this engine build/host. It does not establish deterministic export for arbitrary scenes, other Godot versions, HD-2D/3D, cross-platform builds, compiled executable packaging, signing or publishing.

## 2. Engine input and recovery

Diagnostic script added only after pack export to each disposable fixed project. The existing scene's actual `_process`/InputMap route, not direct movement-rule calls, produced the same results in both runs at a fixed 60 FPS.

| Check | Observed |
|---|---|
| Unrelated key | Initial state (100, 270, false) unchanged |
| Injected keyboard RIGHT, 20 ticks | x 100 → 180 |
| Opposite LEFT + RIGHT, then release | x 180 unchanged |
| Injected D-pad RIGHT, 20 ticks | x 180 → 260 |
| D-pad release and analog axis 0.05 | x 260 unchanged |
| Injected stick axis 1.0, 20 ticks then release | x 260 → 340, then stationary |
| Reach goal | x 740, won=true after 100 further input ticks |
| SceneTree reload | Returned to (100, 270, false); reload error 0 |
| Abrupt process termination | 2/2 owned child processes killed after reaching goal; nonzero exit observed |
| Fresh restart | 2/2 fresh launches in same project/user path returned to initial state and repeated the input/goal/reload check |

This establishes engine-handled synthetic button/axis input, negative/conflicting/deadzone/release behavior, and clean fresh-session recovery after termination. **No physical input or persistent checkpoint restoration is proved.** The original starter has no saved gameplay state; recovery here is restart/reset rather than resuming an interrupted checkpoint. No user input was captured. The execution host had no display or /dev/input device. Native errors/save corruption recovery for a real game remain open.

### Physical-device acceptance handoff (not executed)

On a machine with a trusted existing Godot 4.8 editor and physical keyboard/controller, create a fresh original project and launch it interactively:

```sh
python pipelines/create_project.py --engine godot-2d --output ../gbd-physical-input-review
godot --path ../gbd-physical-input-review
```

Human reviewer records engine version, platform, connected controller type (not serial number), keyboard navigation in all four directions, D-pad and left-stick travel, dead zone/release, opposing keys, reaching goal and visible goal feedback, and fresh launch/reset. Require physical controls and human-visible response; an absent/unmapped controller is blocked/not run, not a pass. No new runtime installation is authorized by this gate.

## 3. Original physics/navigation workload baseline

Three separate headless Godot processes ran identical original workloads on the existing sandbox: x86_64 Linux, AMD EPYC 9V74 80-Core Processor, 9 logical CPUs visible and affinity 9. Headless execution, no display or GPU rendering measured; no frame-rate claim. These synthetic diagnostics are original, do not execute the previously admitted upstream benchmark packages, and make no external calls. Godot physics queried 256 static colliders with known ray hit/miss counts; AStarGrid2D traversed a 40×40 grid with 296 seeded solid cells and boundary endpoints (seed 20261231). Every workload checks hit/path outcomes, not just timing. Each run uses 20 warmup batches followed by 120 measured batches per workload; total 1,440 samples, 115,200 measured raycast queries and 14,400 measured path queries.

| Workload | Queries / batch | Median of run p50 (ms) | Median of run p95 (ms) | Run p95 range (ms) | Median queries/s |
|---|---:|---:|---:|---:|---:|
| 2D physics raycasts | 64 | 0.295 | 0.557 | 0.444–0.616 | 176,147 |
| 2D physics raycasts | 256 | 1.233 | 1.731 | 1.357–1.845 | 193,916 |
| AStarGrid2D paths | 8 | 0.530 | 0.821 | 0.808–3.602 | 13,265 |
| AStarGrid2D paths | 32 | 2.400 | 2.991 | 2.845–3.768 | 12,769 |

Time is measured inside actual query batches using the engine monotonic microsecond clock, not entire rendered frames. Throughput is completed queries divided by measured batch time; warmup excluded. p50/p95/p99 use nearest-rank samples, with raw timings and per-run counts preserved in JSON. The stable physics counts were 32/128 hits and path-point totals 429/1753 respectively. Variability, including a 10.118 ms maximum batch for the 8-path workload, is preserved rather than hidden. These are host-specific diagnostic baselines, not performance budgets, relative engine rankings, user workstation results, GPU rates or full gameplay timings. Target game, hardware, workload and visual/physics tick budgets are required before defining regression thresholds.

## Reproduce

```sh
python tests/reproduce_godot_closure.py
```

Requires an existing trusted Godot editor 4.8 and normal Python 3.10+ invocation (assertions enabled). Four independent disposable exports (two untreated, two fixed), two interrupted/restarted input probes and three benchmark processes. The run fails closed if untreated drift cannot be attributed to the inspected single node identity, fixed packs differ or fail launch, input/restart assertion fails, or benchmark result counts drift. Timings vary by host, so the test does not assert a latency threshold. Temporary directories are not sandboxes. No packs, generated scenes, runtime binaries, upstream code, user/controller captures, or new external sources are committed. No feature expansion, upstream execution, native governance seal, signing or publication claimed.

## Remaining acceptance

- Physical keyboard/controller, visible feedback, and human playtest on supported hardware.
- Persistent game-state schema, malformed checkpoint rejection, and restoration in an actual agreed original game, not the stateless starter.
- Representative gameplay frame-time, memory, navigation-agent and physics budgets on target hardware.
- Other Godot scene exports and platform executable/clean-machine qualification; installed Unity/Unreal and secure web bridge gates remain separate.
- Existing licensing holds and feature-freeze remain intact. Source inventory unchanged: 351 references, 116 upstream repositories, 16 domains. No incremental component is required to resolve this bounded failure.
