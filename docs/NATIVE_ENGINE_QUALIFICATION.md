# Native engine qualification

A single original MIT runner, `pipelines/qualify_engine.py`, covers Bevy, Unity and Unreal without bundling the engines, installing dependencies, accepting engine license terms or activating MCP servers. It produces a new standalone project and local evidence directory. It accepts only explicitly supplied trusted executables and fixed stage arguments. Each stage must return zero and, where specified, emit the success marker and create the expected artifact. Timeouts stop the process tree on a best-effort basis and the report fails closed.

## Current acceptance

| Target | Implemented | Observed result |
|---|---|---|
| Bevy 0.18.1 | Locked Cargo graph, shared rendered/headless ECS, deterministic movement/goal/freeze/reset | Actual headless ECS pass; graphical starter `cargo check` pass; 2/2 dependency-free Rust rule tests pass |
| Unity 6 | Editor scene creation, batch player build, deterministic standalone smoke and failure exit | Runner unit tests pass; **native execution pending** (Unity editor/build support not installed) |
| Unreal Engine 5.6 | UBT editor target build, Python commandlet map creation, standalone game smoke and failure exit | Runner unit tests pass; **native execution pending** (Unreal editor and UBT not installed) |

Bevy verification used Linux x86_64 and Rust/Cargo 1.101.0. It exercised real Bevy App, ECS scheduling, Time and ButtonInput resources with a synthetic keyboard and fixed timestep, not a mock of gameplay. The rendered binary was type-checked, not linked or launched. Visual output, hardware keyboard input and Windows native acceptance remain untested.

## Run locally

Use absolute executable paths to tools you have independently installed and reviewed. Choose a new output directory outside this repository, with an existing parent. On Windows use the native executable, not a batch wrapper. Unreal on Linux may use an executable UBT launcher that accepts UBT's target arguments. The runner supports Windows and Linux only.

```sh
python pipelines/qualify_engine.py --engine bevy --tool /absolute/path/to/cargo --output ../qualification-bevy
python pipelines/qualify_engine.py --engine unity --tool /absolute/path/to/Unity --output ../qualification-unity
python pipelines/qualify_engine.py --engine unreal --tool /absolute/path/to/UnrealEditor-Cmd --build-tool /absolute/path/to/UnrealBuildTool --output ../qualification-unreal
```

For Bevy first fetch the locked dependencies into a reviewed, external Cargo cache from an independently generated starter (`cargo fetch --locked`); the qualification itself is offline. For Unity, supply an activated compatible Unity editor and installed standalone build support for the host. Unity imports a disposable project, creates a fresh scene and builds a development player; the player runs headlessly with `-gbdSmoke`. For Unreal, supply a compatible editor, UBT and C++ build environment. The fresh copy enables the built-in Python Script and Editor Scripting Utilities plugins; the original template is unchanged. It builds the editor module, creates a map, and runs a separate `-game -GBDSmoke -nullrhi` process. Standalone/null-renderer execution is not PIE or packaged-build acceptance. Do not supply smoke flags to an existing editor session.

Each run writes `qualification.json` with source file hashes, stage arguments, per-stage exit status, elapsed time, log hashes and artifact/marker checks. An unsuccessful stage stops subsequent stages. Keep the report and logs together; review their local paths before sharing externally.

Unity API reference: [Build options](https://docs.unity3d.com/6000.0/Documentation/Manual/EditorCommandLineArguments.html). Unreal API reference: [Python editor scripting](https://dev.epicgames.com/documentation/en-us/unreal-engine/scripting-the-unreal-editor-using-python) and [RequestExitWithStatus](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Core/GenericPlatform/FGenericPlatformMisc/RequestExitWithStatus).

## License boundary

Bevy's locally downloaded 0.18.1 package and the inspected bevy_app, bevy_ecs, bevy_input and bevy_time 0.18.1 packages contain identical MIT and Apache-2.0 texts. Exact SHA-256: MIT `508a77d2e7b51d98adeed32648ad124b7b30241a8e70b2e72c99f92d8e5874d1`, Apache-2.0 `a6cba85bc92e0cff7a450b1d873c0eaa2e9fc96bf472df0247a26bec77bf3ff9`. The lockfile is dependency metadata only, not source or binary redistribution. Cargo metadata showed 128 packages (including the original starter) for the Linux headless graph and 293 for the graphical graph at qualification; not all are in the root redistribution allowlist (including Zlib, Unicode-3.0, ISC, MIT-0 and dual-license alternatives). No transitive package source, assets or compiled artifacts are included, no GPL license option is selected for redistribution, and this is **not** a complete runtime/packaging license clearance. Review all licenses and assets before distributing a built game.

Unity and Unreal binaries and proprietary editor functionality remain external. Existing Unity and Unreal MCP candidates remain held for separate endpoint security and licensing review. A native qualification harness does not constitute an MCP controller. No new Gitlinks or upstream license notices are required for the original runner and templates.

## Recorded Bevy evidence

The exact tested template content is identified by the source hashes in the sanitized [qualification receipt](evidence/bevy-native-qualification.json). The source commit recorded there was a local qualification commit; the source hashes are independently reproducible in the merged tree. ECS output: `PLAYTEST PASS: BEVY ECS`; process exit 0. Graphical check: `Finished dev profile [unoptimized]`; process exit 0. Rust independent rules: 2 passed, 0 failed. Raw local logs contain disposable paths and are not distributed.

The same fixed native qualification routes are now exposed through the [original one-shot MCP adapters](ENGINE_CONTROL.md). Fixture-executable orchestration tests passed; actual editors are still required.
