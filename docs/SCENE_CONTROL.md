# Portable scene control v1

The [JSON schema](../schemas/scene-v1.schema.json) and [stdlib contract](../pipelines/scene_contract.py) define the same four MCP tools across Bevy, Unity and Unreal. IDs are unique, ASCII lowercase, and bounded. Canonical axes are right/up/forward; translation is integer millimeters, scale integer thousandths of the primitive's default unit size. The coordinate mapping is Bevy (x,y,-z)/1000, Unity (x,y,z)/1000, Unreal (z,x,y)/10 for centimeters and scale (sz,sx,sy)/1000. Maximum 16 cube/sphere primitives. Duplicate IDs, out-of-range positions/scales, unknown shapes, missing entities, unexpected arguments and capacity violations are rejected. The runtime additionally rejects duplicate IDs and non-integer numeric encodings; JSON Schema alone does not express these application constraints.

| Tool | Contract |
|---|---|
| scene_list | Return sorted canonical snapshot of all managed primitives |
| scene_spawn | Create unique ID, cube or sphere, position and scale |
| scene_transform | Replace position and scale of an existing entity |
| scene_delete | Remove an existing entity |

All four return the complete canonical snapshot. No arbitrary mesh paths, code, editor commands, rotation, hierarchy, materials, animation or external asset imports. This is a bounded first scene contract, not a full scene graph or identical rendering guarantee.

## Bevy: actual ECS acceptance

Build and configure the Bevy control worker as in [engine controls](ENGINE_CONTROL.md). The four new scene tools query real Bevy components and transforms; the worker performs actual spawn, transform and despawn operations. Serialization is returned through scene_list (no file writes); use its JSON as the input to native materialization. The managed scene primitives are metadata plus ECS transforms, not rendered meshes in the headless worker. Existing gameplay controls remain independent. The rendered starter's view has not been connected to the new primitives.

## Unity and Unreal: staged scene acceptance

Configure an isolated planning session and an explicit, nonexistent external output. The same four tools stage a validated in-memory plan; scene_materialize writes it once into a fresh original starter with the native importer. No editor executable or external network is invoked. After materialization, the session is frozen except for reading the snapshot.

```sh
python pipelines/configure_mcp.py --client claude --enable unity-scene --unity-scene-output ../unity-scene --output .local/unity-scene.json
python pipelines/configure_mcp.py --client claude --enable unreal-scene --unreal-scene-output ../unreal-scene --output .local/unreal-scene.json
```

Or serialize any validated snapshot to a local JSON file, then use:

```sh
python pipelines/scene_project.py --engine unity --scene scene.json --output ../unity-scene
python pipelines/scene_project.py --engine unreal --scene scene.json --output ../unreal-scene
```

An example portable snapshot:

```json
{"version":1,"entities":[{"id":"box","kind":"cube","position_mm":[1000,-2000,3000],"scale_milli":[1000,2000,3000]}]}
```

The Unity importer is original C# in the generated project. Run a compatible trusted Unity editor in batch mode on this fresh project, using `-batchmode -quit -projectPath <fresh-project> -executeMethod GBD.GBDSceneImport.Import`. It validates the plan, instantiates built-in primitive GameObjects and saves Assets/GBD/PortableScene.unity; existing output is rejected. It does not alter the build scene list. Native compilation/import/readback is pending.

The Unreal importer is original Python in the fresh project's Scripts folder. It requires a compatible installed editor and a built starter editor module. The materializer enables built-in Python and Editor Scripting Utilities only in that fresh project. Run the compatible Unreal commandlet with the project file and `-run=pythonscript -script=<absolute-path-to-Scripts/import_portable_scene.py> -unattended -nullrhi`. It validates the plan, creates /Game/Maps/GBDPortableScene, places independently installed engine primitive meshes, then saves the map. Existing output is rejected; native execution/readback is pending. Do not use the importer in an unrelated existing project. Both importers emit GBD_PORTABLE_SCENE_PASS only after save. The primitive maps are intentionally geometry-only, with no camera, lighting, gameplay or player start automatically added.

## Acceptance boundaries

Real Bevy generated-MCP parity against the staged contract passed. Native Unity and Unreal generated-MCP plan/materialization tests passed and produced identical serialized snapshots. Unreal importer axis conversion, actor/mesh assignment and save behavior passed a test against a mock editor API. Unity source is not compiled here; neither actual editor was run. No cross-engine visual or actual native scene readback claim. No third-party code or additional dependencies bundled.

The 42-test full regression passed including the explicit real worker; ordinary test discovery skips worker-dependent tests unless GBD_TEST_BEVY_WORKER points to a trusted compiled worker. See [DCC Buddy shared-core screening](DCC_BUDDY_QUALIFICATION.md) for the independent upstream hold.
