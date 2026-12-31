# North Star reassessment and remaining qualification priorities

**December 31, 2026** | Historical baseline `8cd8b9b6db9bd6e99bc48596082626ab76f432db`. The next [Godot closure qualification](GODOT_CLOSURE_QUALIFICATION.md) addresses this round’s PCK failure and extends input/restart and performance evidence; the negative historical result below remains unchanged.

The North Star is a comprehensive, interoperable toolkit and skill collection for human-directed AI game development, not autonomous generation or maximum repository count. The [crosswalk](CAPABILITY_COVERAGE.md) now maps 351 source references from 116 normalized upstream repositories across all 16 lifecycle domains. Source coverage is extensive; end-to-end acceptance is not. Rank by (1) blocking dependency on a playable original game, (2) measurable evidence deficit, (3) ability to qualify without expanding the frozen feature/runtime surface. The ordering below is an evidence-based recommendation, not an authorization to implement features.

## Remaining priorities

| Rank | Capability gap | Current evidence | Next acceptance gate / boundary |
|---|---|---|---|
| P0.1 | Complete original, playable vertical slice and provenance | Repeatable independent diagnostic assets/handoffs, starter smokes, narrative checks; no AI-generated original game demonstrated end to end. | Select one engine and an owned original game brief; evidence of art/geometry/audio/narrative, assembly, gameplay and failure recovery, with measured hash/rights manifest and human-reviewed playability. Authorized existing routes only; generated media/model rights and any API spend require separate consent. |
| P0.2 | Gameplay input and failure recovery | Existing fixed-step movement-rule trace and engine-dispatched keyboard/controller trace; bounded scene reload and interrupted-process fresh restart now evidenced. | Physical keyboard/controller and visible/audio gameplay acceptance; full gameplay state/physics replay with divergence checks; production persistent checkpoint integration and larger state schemas. Isolated original JSON recovery, malformed state and interrupted commit checks passed separately. No change to scene operations or runtime. |
| P0.3 | Reproducible engine package and provenance | Commit-pinned source ZIP byte-identical; earlier PCK drift isolated to random PackedScene node identity; 2/2 clean fixed Godot 4.8 2D pack exports raw-byte identical and launch; [official-template Linux x86-64 executable](GODOT_RELEASE_PERFORMANCE.md) also repeated byte-identically and launched. | Broader project/platform coverage, clean-machine acceptance and provenance/signing; no generalized engine export claim. |
| P0.4 | Multi-engine parity and secure control | Four targets have bounded headless smoke; Unity/Unreal installed-editor acceptance and Three.js MCP containment pending. | Trusted installed editors and exact qualification jobs; authenticated containment evidence before any live bridge. Prerequisite-dependent, no installation or activation authorized. |
| P1.1 | Game-specific performance and navigation | Generic benchmark source and official Godot workloads referenced; original seeded headless physics/navigation batch distributions and throughput recorded across three runs; 32/128-actor integrated CPU workload measured across six independent runs. | Actual game workload, rendered frame-time and memory budgets on target hardware; no upstream benchmark runtime or supplemental assets assumed. |
| P1.2 | Accessible input and persistent game rules | Remapping/localization, save and ability/inventory source; configurable accessible settings reference added. | Keyboard/controller remap, settings persistence and production save integration, accessible menus, human screen-reader/localization and progression/balance tests. Bounded invalid/missing-save fallback tested separately. Single-binding source is not accessibility conformance. |
| P1.3 | Art/animation/audio coherence | Diagnostic UV/PBR/rig/audio asset checks and source references. | Original coherent rig, skin/retarget, animation export, material complexity, narrative/audio timing and spatial mix, engine import budgets; no media/voice/model acquisition without rights. |
| P2 | Specialized world, networking, modding, VFX | Source coverage across all domains; no service or runtime enabled. | Qualify only when an original game requires them. Respect existing fluid deferment, untrusted content containment, upstream licensing holds, and feature freeze. |

The first P0 blocker depends on an actual game brief and human acceptance; do not claim that assembling synthetic diagnostic fixtures establishes it. P0.4 remains important for multi-engine coverage but is not a prerequisite to a one-engine vertical slice. No new engine runtime, platform export templates, credentials, publishing, external source execution, or paid model/API route has been activated.

## Current evidence round

```sh
python tests/reproduce_north_star_checks.py
```

Requires an existing trusted Godot editor (4.8 used) and Python 3.10+. Two disposable directories were generated using the existing `create_project.py` route. The original starter files are unchanged. The diagnostic script injects synthetic key events into the actual Godot Input engine and lets the existing scene run its normal process callback at a fixed 60 FPS; it does not call the movement rule directly. The exporter uses an ephemeral Linux data-pack preset, a separate user-data/config/cache directory, the installed editor's built-in import and pack export, and an empty launch directory. No export template or upstream package installed, no user input captured, no new production feature; temporary directories are not sandboxes. [Measured JSON](evidence/north-star-qualification.json) records exact source hash inventory, script hash, versions and measurements.

| Check | Result | Limits |
|---|---|---|
| Existing engine input | 2/2 200-tick traces identical; first goal at tick 169; unrelated F9 input causes no movement for initial 10 ticks; after key release 23 stationary ticks at x=768; altered LEFT event first diverges at tick 100. | Synthetic engine-dispatched keyboard, fixed FPS, same host; no physical-input, visual, physics/network or cross-platform acceptance. |
| Engine data-pack functionality | 2/2 6,044-byte Godot PCK exports separately load in an empty directory with existing Godot and emit `PLAYTEST PASS`. | Data pack only, not a standalone platform executable, installer, signed artifact, or distribution acceptance. The input probe was added after export and is not in the pack. |
| Engine data-pack byte reproducibility | **FAIL / OPEN:** both packs had identical source-file hashes, equal sizes, but different SHA-256 digests. | Root cause not yet isolated; compare generated metadata/resource identities and pack entries before recommending a remedy. Retain negative evidence; do not normalize or hide the drift. |
| Upstream admission | Three MIT scopes, 46 exact-pinned file references: official Godot physics/navigation benchmark workloads and GWJ accessible options. | Source only, not installed, imported, executed or performance/accessibility certified. See [admission register](COMPONENT_ADMISSION.md). |

The harness exits nonzero for input reproducibility failure or failed pack creation/launch. Pack byte identity is separately measured and recorded as a gate; a successful harness invocation is not an assertion that this gate passed. No generated pack, diagnostic asset, runtime or upstream file is committed. No signed attestation is claimed.

## Next round

P0.3’s bounded clean-export byte drift investigation is now resolved for the original 2D Godot 4.8 starter; proceed to separately approved platform package acceptance. Continue P0.2’s visible/physical input acceptance where the required environment and human review exist. The prior dataset is historical; see [the follow-up](GODOT_CLOSURE_QUALIFICATION.md). P0.1 should be scheduled using a separately agreed original brief and clear rights/acceptance conditions. Use the newly admitted workloads and accessible option methods to define bounded tests, not to introduce features. Hold native editor and bridge gates until prerequisites are established; keep upstream clarification and license exclusions unchanged. Feature development remains paused.

## Delivery and recovery follow-up

[Current qualification](GODOT_DELIVERY_RECOVERY.md) narrows P0.2/P0.3 and P1.2 with isolated checkpoint recovery and byte-reproducible one-file custom Linux x86-64 exports. No production persistence or official release-template qualification; physical/human playtest remains NOT_RUN. Preserve prior negative evidence and prioritize actual target-hardware playtest and official-template/clean-machine acceptance before a complete-game handoff.

## Official release and gameplay performance follow-up

[Current evidence](GODOT_RELEASE_PERFORMANCE.md) closes the bounded official-template Linux x86-64 2D release reproducibility and same-host launch gate; integrated seeded arena CPU workload now has six measured repetitions and retained outliers. Physical/human, clean-machine, other-platform export and target-game render/memory budgets remain open. The [active-build readiness guide](ACTIVE_BUILD_READINESS.md) recommends starting a separate original game with the strongest qualified route while preserving the reference repository freeze.
