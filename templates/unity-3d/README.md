# Unity 3D starter

**Qualification:** original source project with batch-build and standalone-smoke harness, not yet compiled or playtested in Unity. Target: Unity 6 (6000.0 LTS series), built-in render pipeline. No Unity installation, package source, generated scene or proprietary game asset is included.

1. From the orchestrator run `python pipelines/create_project.py --engine unity --output ../my-unity-game`.
2. In Unity Hub add that project from disk and open with a compatible installed Unity 6 editor. Use a disposable project for the first run; if offered a version upgrade, review it first.
3. Set **Active Input Handling** to Input Manager (Old) or Both, since this minimal starter uses built-in keyboard polling. An editor restart may be needed.
4. Allow import/compilation to finish. Choose **Game Builder Deluxe > Create Prototype Scene**, then open the resulting `Assets/GBD/Prototype.unity`. This is intended for a new project: it replaces the build scene list with the prototype and never overwrites an existing prototype scene.
5. Press Play. Move the green cube with arrows/WASD, reach the gold beacon, and reset with R. Look for `PLAYTEST PASS` in the console. For an independently built standalone player, the opt-in `-gbdSmoke` argument moves to the goal, checks frozen movement and reset, then exits with a success or failure code.

The C# source and scene-building command are implemented; there is no prebuilt scene or binary. Unity Editor/editor license is the operator's independently acquired runtime. See [engine qualification](https://github.com/Knapp-Kevin/game-builder-deluxe/blob/main/docs/ENGINE_QUALIFICATION.md) for the optional external Unity MCP/ACP routes; they are **not** installed by this starter.

Use the [native qualification runner](https://github.com/Knapp-Kevin/game-builder-deluxe/blob/main/docs/NATIVE_ENGINE_QUALIFICATION.md) to build and smoke-test a fresh project with a trusted editor and the appropriate standalone build support.
