# Existing workflow reproducibility qualification

**December 31, 2026** | Baseline `5cfec259ff8d1577bcbbd362e8e6c7e8bcb24344`. Two independent temporary directories; original diagnostic inputs only. Python 3.12.16, Godot 4.8.stable.official.6b1d9928d, Blender 4.3.2. All programs already locally available; no package installs, upstream code execution, MCP activation, external service, credentials or model downloads.

## Reproduce

From a clean checkout with independently obtained trusted Godot and Blender binaries on PATH, run:

```sh
python tests/reproduce_workflow.py
```

The test harness is opt-in, not a production pipeline or automatic test discovery. It generates a simple original alpha PNG, a Blender unit cube GLB and a diagnostic impulse WAV (not music or voice); validates assets, validates the existing original narrative, materializes all three Godot starter projects through the existing factory, runs each existing smoke test, imports the three test assets into the 3D project and loads them in Godot. Negative checks reject truncated PNG, a cube exceeding the declared triangle budget and attempts to overwrite all three existing projects. No assets are committed. Temporary directories are not security sandboxes. Tool versions and input and source hashes are recorded in the [machine-readable results](evidence/workflow-reproduction.json).

| Evidence | Observed |
|---|---|
| Independent runs | 2/2; identical asset bytes, source digests, and normalized results |
| Starter smoke | 6/6 (3 per run) |
| Asset validation | 2/2 PNG (16×16 RGBA), 2/2 GLB (12 triangles) |
| Godot import/load | 2/2 PNG, GLB PackedScene instantiation, WAV load |
| Narrative validation | 2/2: 3 nodes, 2 choices, 2 endings, 3 state variables |
| Fail-closed cases | 10/10 (five per run) |

The evidence is unsigned, local observational evidence, not independent attestation. File hashes are repeatable in this particular environment, not a cross-version/platform guarantee. This does not test generative models, render visual quality, speech, human input, deterministic long gameplay replay, PBR baking, or cross-engine runtime. Unity/Unreal editor gates and complete playable game acceptance remain outstanding. No feature or runtime route added.
