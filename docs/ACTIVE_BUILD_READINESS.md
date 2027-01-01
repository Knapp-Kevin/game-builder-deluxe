# Active game build readiness

**Assessment: ready as a human-directed reference and project foundation; not qualified as an autonomous or production-ready game-generation platform.** December 31, 2026.

Game Builder Deluxe's North Star is a comprehensive, interoperable toolkit and reference for building original games through AI-assisted development. The registry's 351 references across 116 upstream repositories and 16 lifecycle domains are *source coverage*, not 351 running integrations. The eight original starters and bounded reproducible qualifications make this an actionable reference rather than a link directory.

## Recommended starting routes

| Target | Reference readiness | What still needs project-specific acceptance |
|---|---|---|
| Godot 2D | Strongest qualification route: factory, headless game, asset handoff, fixed-step replay, stable PCK, isolated save recovery and representative CPU workload; see [qualification](GODOT_RELEASE_PERFORMANCE.md). | The actual original game, visual/accessibility review, physical controls, integrated persistence, target rendering/memory budgets, clean-machine platform acceptance. |
| Godot HD-2D/3D | Original starters with bounded smoke; Blender UV, four-map material bake and matched-axis two-bone retarget fixture evidence. | Scene-complexity, real art/rig integration, performance and official packaging independently per project. |
| Phaser / Three.js | Source-first web projects with locked runtime dependencies and bounded browser smokes. | Real device/browser matrix and accessibility; held Three.js DevTools control boundary. |
| Bevy | Original native source, ECS and graphical compile evidence, bounded engine-control operations. | Actual visual/physical gameplay, target native package and runtime prerequisites. |
| Unity / Unreal | Useful planning and original native starter source; bounded batch/scene-plan harness. | Trusted installed editor, live import and editor execution, physical/visual gameplay and packaging; live bridge held. |

See [engine starter evidence](ENGINE_STARTERS.md), [asset production evidence](PRODUCTION_QUALIFICATION.md), and the [capability crosswalk](CAPABILITY_COVERAGE.md). These are evidence classes, not a claim that each tool is compatible with each engine.

## Using the repository during an active build

1. Pin a reviewed main revision as a **reference checkout**, separate from the actual game repository. Read [AGENTS.md](../AGENTS.md), [the governance and licensing policy](../GOVERNANCE.md), and the [workflow evidence](WORKFLOW_REPRODUCTION.md). Validate source pins and licenses locally. Do not activate the curated upstream source references by default.
2. Agree an original game brief, genre, target platform, controls, art direction, acceptance metrics and project-specific content rights. Choose **one** production engine; start with the strongest verified route unless the game requires another. For character-led builds where rendering depends on asset fidelity, first compare isolated authoring candidates under the [character production playbook](CHARACTER_PRODUCTION.md). Select the production target after visual and motion acceptance and test the approved asset's actual export/runtime quality, rather than inferring a renderer decision from a diagnostic mesh. An authoring environment is not the shipping architecture.
3. Use the existing factory to create a new project directory outside this checkout. For a Godot vertical slice:
   ```sh
   python pipelines/create_project.py --engine godot-2d --output ../my-original-game
   godot --headless --path ../my-original-game -- --smoke
   ```
   This creates the original starter and verifies its movement/goal behavior. It is not an implementation of the intended game.
4. Select only applicable sources from the crosswalk and scope locks, validate the rights and runtime prerequisites separately, and use explicit project paths and bounded authorizations. Maintain a project asset/provenance manifest. Keep generated assets, dependencies, save data and exports in the separate game project, not the reference checkout.
5. Build and qualify a small vertical slice of real gameplay: one loop, input, art, audio where appropriate, feedback, recoverable state, deterministic checks and target hardware budgets. Record logs, failures and human playtest results. Run official platform packaging with matching trusted templates and test on clean supported hardware before distributing anything.
6. Contribute only generally reusable, verified refinements to Game Builder Deluxe under its existing admission and owner-approval boundaries. The separate project's feature development does not change the reference repository's feature freeze.

## Explicit limits

The repository has no blanket runtime, rights, UI/UX or security approval for curated sources. Source locks and licenses establish an admission scope, not runtime promotion. The diagnostic save fixture is not a production save implementation; the representative headless arena is not a GPU benchmark or game-specific release budget. No complete original generative-AI game workflow, autonomous agent integration, official release across all engines/platforms, physical/human playtest, clean-machine distribution, signed artifact or end-to-end production readiness is claimed.

An active builder should use this as the **technical playbook, tool selection registry and starting source**, not treat it as a monolithic dependency or outsource game judgment to the toolkit. The next North Star milestone is a separately agreed playable original vertical slice, with actual project-specific evidence and human acceptance.

## Practical vertical-slice handoff checklist

For separate original builds, use the following gates in order. These are reusable acceptance methods, not a reference to, incorporation of, or public disclosure of any beneficiary game. Keep each game and its evidence in its own repository or authorized private handoff.

| Gate | Evidence required |
|---|---|
| Brief, scope and rights | Original premise, engine/version, controls, gameplay loop, failure/exit states, performance target, rights manifest. State which creative routes were actually used. |
| Factory and authoring | Record the exact Game Builder Deluxe revision and factory output; put game-specific edits and generated assets in the separate project. Validate actual assets and meaningful narrative structure, not just test fixtures. Keep new source and stable import/resource IDs under that project's version control. |
| Functional game loop | Exercise actual engine input dispatch for movement/actions, successful completion, at least one loss state and restart. Compare independently repeated logical traces and an independently derived expected result where practical. Synthetic input is not physical playtest. |
| Integrated state recovery | Test a real game's save contract across fresh processes, schema/version and invalid/bounded input cases, fallback to a previous valid checkpoint, and explicit new-run reset. Record what persistence/durability/security cases remain unproved. Do not promote an isolated reference fixture into a production save library. |
| Repeatable delivery | Compare two independently exported data packs or packages from the exact source revision, launch both in clean launch directories and check actual gameplay result (not just exit status). Pin relevant resource IDs, asset import metadata, exporter options and runtime versions. A data pack needs its engine; same-host headless launch does not qualify a native executable or clean-machine distribution. |
| Measured playability | Record headless functional timing separately from target-device rendered frame time, memory, actual control feedback, accessible input and human playtest. Document outliers/failed gates, not only successes. |
| Handoff and evidence | Supply exact source revision, asset hashes/provenance, reproducible build instructions, test output, qualified artifact hashes, unresolved gates and ownership/distribution boundary. Deliver only the authorized private game materials; do not admit it as a toolkit component or fixture. |

Practical testing should inform this checklist and existing capability gaps, not trigger automatic revisions to the toolkit's production code. Missing manual/target-device gates remain open even if deterministic replay, saves and package hashes pass. The separate game project is the place to implement game-specific features while the reference repository remains frozen.
