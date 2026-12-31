# Five-priority production qualification

**December 31, 2026** | Source baseline `0192559a18ac3ace064850532d91f386643ea97b`. Two independent temporary directories; existing local Blender 4.3.2, Godot 4.8 and Git; original synthetic geometry, shader constants and rigs only. No new runtime installation, upstream code execution, network/API calls, model downloads, third-party assets or feature changes.

## Reproduce

```sh
python tests/reproduce_production_checks.py
```

Use a clean checkout and separately obtained trusted Blender and Godot on PATH (Python 3.10+). To reproduce the exact historical source ZIP with the recorded commit, Git must have that commit locally; the harness intentionally tests its current HEAD, so package hashes differ on later commits. For the recorded run, only the test harness was untracked on baseline; it is now published with its hash. This is opt-in test code, not a production pipeline. Temporary directories are not sandboxes. [Measured JSON](evidence/production-qualification.json) records the exact source commit and script SHA-256, versions, outputs and measurements.

| Capability | Observed result | Explicit limit |
|---|---|---|
| UV unwrapping | 2/2 original Blender cube smart-project runs: 24 loops, six positive-area faces in [0,1], zero positive-interior convex polygon overlap pairs | No general complex/concave topology, seam quality, distortion or engine import |
| PBR map baking | 8/8 generated 32×32 PNG maps (base color, roughness, tangent normal and metallic scalar via emission transfer); all validated by existing PNG validator; identical hash per map across runs | Uniform authored material diagnostic, not arbitrary texture/material or high-to-low-poly transfer; alpha-positive texels are not an island coverage metric |
| Rotation retarget | 2/2 runs, six bone/frame orientation comparisons per run; two original rigs with matched rest axes, 1 and 1.5 unit bone lengths; reported angular error 0 rad at frames 1, 5, 9; target chain moves | Known mapping and same rest-axis orientation, no automatic mapping, animation baking/export, skinning or arbitrary humanoid |
| Fixed-step gameplay replay | 2/2 Godot starter traces: 180 ticks at 1/60 s; trace hashes identical; altered input at tick 140 first diverges at tick 140; each original reaches goal at least once | Direct invocation of existing movement rule, not physical input, full gameplay recorder, physics, networking or cross-platform determinism |
| Reproducible source packaging | 2/2 independent Git commit-pinned ZIP archives: exact same archive hash, five tracked entries verified against Git blobs, extracted starter smoke passes | Source distribution only, not engine binary packaging, dependencies, signing or publishing |

No generated fixture or archive is committed. The measured SHA-256 values apply to this environment and baseline only; neither the archive nor the evidence is signed. Source admission of other tools does not constitute operational validation of those tools. Feature development stays paused.
