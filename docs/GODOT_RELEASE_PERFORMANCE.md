# Official Godot release and representative gameplay baseline

**December 31, 2026** | Baseline `de373e0f62575c302be8d8d2a1061bc7709b8e0c` | [Official release evidence](evidence/godot-official-release.json) | [Gameplay measurements](evidence/godot-gameplay-baseline.json)

Qualifies the unchanged original Godot 4.8 2D starter with an official release template and an original integrated headless arena diagnostic. The previous [custom-template packaging and checkpoint diagnostic](GODOT_DELIVERY_RECOVERY.md) remains historical evidence. The feature freeze, tool/runtime admission boundaries and licensing policy are unchanged.

## Official release template: PASS (bounded Linux x86-64)

The owner separately authorized acquiring the matching official Godot 4.8 export template archive, verifying it in a disposable workspace, and executing only its Linux x86-64 release member. No global template install, distribution, additional engine activation or external-source admission was authorized.

Acquisition source: [Godot official 4.8 release archive](https://godotengine.org/download/archive/4.8-stable/) and [Godot official GitHub release](https://github.com/godotengine/godot-builds/releases/tag/4.8-stable). The GitHub release metadata lists the archive size and SHA-256; the downloaded `SHA512-SUMS.txt` was also matched against its release metadata SHA-256 before reading the archive SHA-512. Both archive digests matched. These authenticate integrity against the official release metadata; no independent signature verification is claimed.

| Artifact/property | Recorded value |
|---|---|
| Official archive | `Godot_v4.8-stable_export_templates.tpz`, 1,351,038,273 bytes |
| Archive SHA-256 | `b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78` |
| SHA512-SUMS.txt SHA-256 | `e569114d7006b63d3c95b1a6bd14afa81c71d01c35612454b45c88d66d8a7d61` |
| Archive SHA-512 | `1a9f118018565249d83751c9278940b08c1c00bf5c02951a55741a122cefed497fe7178832ec3818b3887f7adab03b0e4f07b0526080325292d2a08679f7e307` |
| Extracted official release template | `templates/linux_release.x86_64`, 75,827,976 bytes |
| Template SHA-256 | `b82e14a8372e07ac58abf333459175bbe2c156e2c66258390dcc7adb4900a535` |
| Editor and template versions | `4.8.stable.official.6b1d9928d` |
| Both exported executable sizes | 75,834,024 bytes |
| Both exported executable SHA-256 | `19d1395af9b97e741250d1856f5ff3e90470582547c403197ae9624b10bff1f1` |
| Embedded PCK section size / SHA-256 | 6,048 bytes / `22fd1109a1085e12e642a2b218be91dc47b6469cb238024038428e7fa1fe9306` |
| Export / isolated headless launch | 2/2 exit zero; 2/2 `PLAYTEST PASS`; zero companion PCK files |

The reproducer verifies both archive digests before reading archive members. It extracts only `templates/version.txt` metadata and the single expected ELF member, reads the unmodified template version, places one local copy per run in independent disposable XDG-data roots at Godot's standard template lookup path and invokes the ordinary Godot `--export-release` route with embedded PCK enabled. Each independent generated project uses the existing stable root-node identity. The exporter produces one ELF, each executable is moved to an empty launch directory and launched without invoking the editor path, and the full executable and actual embedded pack bytes are hashed. There is no custom-template modification in this round. The template archive, extracted ELF and generated executables are not committed or published.

This is repeatable, official **2D Linux x86-64 release packaging and headless same-host launch**, not installer, clean-machine, other starter/platform, signing, graphical, human or distribution acceptance. The engine and bundled dependencies retain their own notices/licensing; complete release distribution review still applies.

## Representative integrated headless gameplay workload

An isolated original arena diagnostic instantiates the original 2D starter, uses its existing movement rule at fixed logical 60 Hz, and enters/exits the actual goal. In one combined tick it updates player movement, actor transforms, staggered AStarGrid2D pursuit paths and physics line-of-sight queries around 42 static obstacles. The 32/128 simulated actor tiers, 24-tick path-refresh period, fixed seed 20261231, 60 warmup ticks and 360 measured ticks per process define a repeatable *game-like CPU surrogate*, not a promised capacity for an actual game. The two actor counts use the same seeded scene definition but separate projects and processes.

Three independent repetitions per tier were recorded after the archive download and release exports finished. An earlier exploratory run overlapped the acquisition and was not selected as the timing baseline; all six exploratory traces also matched their respective tiers. The committed JSON retains each measured timing sample, including the final run's outliers, with deterministic checkpoint traces and counts.

| Metric per final run (range across three runs) | 32 actors | 128 actors |
|---|---:|---:|
| Measured ticks | 360 | 360 |
| Visibility raycasts | 11,520 | 46,080 |
| Path queries | 480 | 1,920 |
| Blocked rays | 1,872 | 7,031 |
| Actor movement updates | 11,484 | 45,780 |
| Goal-active sampled ticks | 21 | 21 |
| Script p50 (ms) | 0.057–0.063 | 0.205–0.226 |
| Script p95 (ms) | 0.143–0.538 | 0.631–1.353 |
| Script p99 (ms) | 1.086–1.973 | 1.016–3.145 |
| Worst script sample (ms, across three runs) | 57.618 | 29.445 |
| Script samples above 16.667 ms (across three runs) | 1/1,080 | 2/1,080 |
| Headless tick-to-tick p95 (ms) | 1.740–2.586 | 1.410–2.801 |
| Headless tick intervals above 16.667 ms | 1/1,080 | 5/1,080 |
| Engine static allocator peak per process (bytes) | 47,865,457 | 48,672,435 |

All six runs reproduced the correct operation counts and their tier-specific checkpoint trace; totals across the 2,160 measured ticks: 172,800 raycasts, 7,200 path queries, and 171,792 actor movement updates. Runtime measurements come from Godot's monotonic microsecond clock on the recorded Linux AMD EPYC host; script timing excludes trace checkpoint generation, startup/import, rendering and most engine frame overhead. The headless tick interval includes scheduling and engine loop overhead but is **not rendered frame time**. Static allocator memory is not process RSS, VRAM or an application memory limit. The 16.667 ms line is a comparison to a nominal 60 Hz logical tick, not an accepted release SLA. Host scheduling and elapsed variation are retained, including misses; the run does not establish sustained real-time 60 FPS. Actual visuals, animation, audio, complex physics, crowd avoidance, networking and game content are not modeled. Target hardware, rendered p95/p99 frame times, memory and project-specific budgets remain unestablished.

## Reproduce and verify

```sh
# Requires the exact authorized and independently acquired official archive.
python tests/reproduce_godot_official_release.py --archive /path/to/Godot_v4.8-stable_export_templates.tpz
python tests/reproduce_godot_gameplay_baseline.py
python -m unittest discover -s tests -v
python pipelines/audit_licenses.py
```

Use an existing trusted matching Godot editor, Python 3.10+ with assertions enabled and existing `readelf`. Both diagnostic runners operate on disposable directories; the official archive is explicitly supplied and never fetched by the reproducer. The workload is measure-only with functional invariants, not a timing threshold that blocks on a shared host. No physical display/device was available; manual device review remains a gate. No official executable, archive, runtime, feature or source reference is distributed from this repository.

See the [active build readiness assessment](ACTIVE_BUILD_READINESS.md) for the recommended path toward a separately scoped original game. The next narrow packaging gates are clean-machine Linux and independently authorized target-platform tests, and the next performance gate is an actual project's rendering and gameplay budget.
