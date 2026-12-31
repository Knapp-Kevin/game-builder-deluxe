# Godot physical playtest, persistent state and executable delivery qualification

**December 31, 2026** | Baseline `b65d41750215f78fc42665d6f952a083c63852b1` | [Machine-readable evidence](evidence/godot-delivery-recovery.json) | [Previous PCK, input and workload qualification](GODOT_CLOSURE_QUALIFICATION.md)

This is an opt-in qualification of the original Godot 4.8 2D starter on the recorded Linux x86-64 host. It adds only test code, evidence and documentation. The starter retains its deliberately stateless runtime, stable scene identity and existing input bindings. No upstream save component, production feature, engine route, download, binary distribution or publishing is enabled.

## Persistent-state recovery

The diagnostic fixture loads the actual starter scene and uses its original movement rules. It writes a versioned, bounded JSON checkpoint containing position and goal status, closes the staged file before same-directory rename, and restores the validated state into the scene from a separate process. It rejects unknown schema, non-numeric or non-finite coordinates, out-of-bounds positions, inconsistent goal status, extra fields, oversized records and malformed JSON. The pre-existing backup is deliberately established by the test, not a claimed production backup-rotation strategy. Recovery does not modify corrupt inputs; if no valid copy is available it returns the initial state.

| Case | Expected acceptance |
|---|---|
| Save and independent process restore | Goal state (770,270,true) restored; continue to (650,270,false). |
| Kill after staging, before rename | Old primary remains byte-identical; staged file ignored; goal state restored. |
| Kill after rename | Latest committed state (650,270,false) restored; no staging file. |
| Truncated, unknown version, invalid position/type, inconsistent goal, extra key, oversized, missing primary | Valid backup (340,270,false) restored, input and backup unchanged. |
| Both invalid | Initial (100,270,false), both invalid files unchanged. |

**Observed: 2/2 independent recovery runs matched.** Both process-kill boundaries and all nine malformed/missing-state cases passed in each run.

The harness is not a production save system. It does not establish power-loss or hardware durability, disk-full behavior, multi-writer locking, malicious filesystem/symlink containment, duplicate-key rejection, encryption, schema migration, arbitrary gameplay serialization or SaveKit security. The interruption test kills only its controlled child after a flushed/closed file and recorded marker. Process interruption is not a simulated power failure.

## Executable packaging

The host has an existing trusted Godot editor binary, but no official matching installed release template. An embedded export using the unmodified editor as a custom template exits unsuccessfully: `Executable "pck" section not found`. A failed artifact is rejected even if it happens to launch. A disposable derived copy adds the missing ELF section with existing GNU objcopy; Godot's own exporter then writes the embedded PCK and fixes the section metadata. Two independently generated source/import directories, XDG roots, and derived templates are used. The export must return zero without an error, contain one executable with an embedded GDPC section, and run from an otherwise empty directory without invoking the installed Godot path.

**Observed:** 2/2 independent exports completed successfully and passed standalone smoke. Both were 138,924,488 bytes with SHA-256 `63e7ec736eee6c11ddc23a9a125dcfb16a138f0e1b4cff2f16243426a413f421`; embedded PCK section: 6,056 bytes (including embedded framing), SHA-256 `ba5d98ece805f58c058a7bc8756b57d8098f4830017622cc2bf7a0b9a1abb763`. No companion files; the unmodified-template control returned exit 1. Parallel editor attempts were abandoned after resource-related process termination; the recorded successful runs use sequential export.

This is a **tools-enabled custom Linux executable diagnostic**, not an upstream official release export template, production installer or clean-machine compatibility result. It depends on the tested host's ELF loader and libraries. No binary is committed or distributed, and no third-party notice/distribution review, signing, platform security assessment or other platform qualification is claimed. An actual installed matching release template and supported clean target are required for distribution acceptance.

## Physical device playtest

**NOT_RUN.** The host has no display session and no `/dev/input`. Prior engine-injected keyboard/controller events remain synthetic evidence, not physical-device acceptance. No physical input has been simulated or reported as real.

For manual qualification with an existing trusted editor on target hardware:

1. Create the unchanged 2D starter using `python pipelines/create_project.py --engine godot-2d --output <new-project>` and launch `godot --path <new-project>` without `--smoke`.
2. Record OS, Godot version, device type/OS mapping, controller connection and renderer. Observe visible movement and goal feedback with physical arrow keys, D-pad and analog axis. Check release, opposing direction, deadzone and loss/reacquisition of focus. Unplug/reconnect a controller and verify no stuck movement or crash.
3. Retest after closing/reopening; the current production starter intentionally resets. Record pass/fail for each actual device and visible response, any drift or accessibility issue, and reviewer/date. Keep private input footage local unless sharing is authorized. Do not claim production persistence from this manual run.
4. Separately repeat official release-template export and launch on supported clean hardware when the required template is available and approved; capture hashes, exit codes, template version/hash and target dependencies.

## Reproduce

```sh
python tests/reproduce_godot_delivery_recovery.py
```

Requires trusted existing Linux x86-64 Godot 4.8, Python 3.10+ with assertions enabled, GNU objcopy and readelf. The original source, generated probes, templates, executable and JSON data are disposable. The opt-in probe intentionally writes only to private temporary directories, invokes existing local tooling and records no user state. A repeated source hash alone is insufficient: the harness asserts identical full executable SHA-256, embedded pack metadata, independent runtime smoke, and identical recovery results. Run the normal regression suite and license audit independently.

Source inventory is unchanged: 351 references from 116 upstream repositories in 16 domains. Feature expansion and runtime activation remain paused.
