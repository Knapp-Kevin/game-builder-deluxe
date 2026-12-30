# Opt-in external asset routes

Qualification date: 2026-12-29. These are original MIT orchestration adapters, not bundled upstream tools. The exact source pins and license hashes are in [external_adapters.json](../external_adapters.json). Obtain external tools in a sibling directory; do not install inside this repository. Commands below assume a shell in the repository root. Review dependencies and source before installing or running. The adapters do not download or install anything.

## Pixelorama: pixel art export

1. Clone [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) to `../Pixelorama` and detach at `f6ea1d2ec4a82f9d6c6f0835140dba0f165cb7fa`.
2. With Godot 4.8 on PATH, initialize the editor import cache using `godot --headless --path ../Pixelorama --editor --import --quit`.
3. Supply an owned RGBA PNG and an unused output path in an existing directory:

```sh
python pipelines/external_assets.py pixelorama --source ../Pixelorama --input sprite.png --output sprite-2x.png --scale 2
```

The tested path exported a 16x16 original transparent sprite to 32x32, pixel-perfect against nearest-neighbor scaling (RGBA bytes compared). PNG SHA-256: `e73c794ea7dbf7743e2f85a2783be50773ea029f35b55b6969d474bddc27e312`. Editor import emitted shader warnings; animation, tilemaps and interactive editing were not exercised. The root license is MIT, but the checkout includes GPL installer utilities and CC0/Unlicense components; it is excluded from Gitlinks and redistribution.

## Sculta: procedural 3D

1. Clone [Sculta](https://github.com/wrong-nebula/sculta) to `../sculta`, detach at `36d0cfe89252ebdfd3bd8918f3783af2e897d275`.
2. In the external checkout, use Rust 1.101.0 (tested) and run `cargo build --locked --release -p sculta-cli -p sculta-mcp`.
3. Create your own short `.sculta` file. For example, `crate = box(2, 1, 1)`.

```sh
python pipelines/external_assets.py sculta --source ../sculta --input crate.sculta --output crate.glb --max-triangles 100000
```

Three original asset programs passed: box (12 triangles), cylinder (124), and plate with circular cutout (144). All were reported watertight by Sculta and passed the orchestrator's structural GLB checks. Native CLI SHA-256 on this Linux build: `af9d0d3427a6571220cbfd6706b63b5d92a2541879a2bb92430aef566cc76405` (not a cross-platform expectation). Native MCP 0.6.0 initialized, listed four tools and evaluated a unit box in a bounded temporary directory. To manually configure the MCP, use the absolute path to the external `sculta-mcp` executable and arguments `--root /absolute/path/to/approved/project`; never omit the root. This is not an automatic config-generator binding.

Sculta is complementary to Blender, not a rigging or animation replacement. The source MIT and fastlibjpeg MIT notices were inspected. Prebuilt WASM, reference assets and the wider tree are not cleared. Locked Rust metadata includes `unicode-ident` with an additional Unicode-3.0 license outside the strict allowlist; no external crates, source or binary are distributed here.

## Kokoro: local speech

1. Clone [Kokoro code](https://github.com/hexgrad/kokoro) to `../kokoro`, detach at `dfb907a02bba8152ca444717ca5d78747ccb4bec`. Its exact root LICENSE is Apache-2.0.
2. In a separate Python 3.12 environment outside this checkout, install reviewed runtime dependencies. Tested key versions: torch 2.9.1+cpu, transformers 4.48.3, misaki[en] 0.9.4, spaCy 3.8.21, en_core_web_sm 3.8.0. Install the pinned Kokoro checkout using its documented dependencies; this is a tested version subset, not a fully locked environment.
3. Obtain the three files in the registry from [the pinned publisher model revision](https://huggingface.co/hexgrad/Kokoro-82M/tree/f3ff3571791e39611d31c381e3a41a3af07b4987), retaining the voices subdirectory. Check hashes before running. The model card declares Apache-2.0 but no standalone model LICENSE was recovered; voice provenance is not independently established. Use only when your intended use and voice rights have been confirmed.
4. Write a short original NPC dialogue into a UTF-8 text file, then invoke the isolated runtime:

```sh
python pipelines/kokoro_speech.py --source ../kokoro --python ../kokoro-runtime/bin/python --model ../kokoro-model --text dialogue.txt --output dialogue.wav
```

Use the equivalent interpreter path on Windows. No network lookup is intended: the worker sets Hugging Face/Transformers offline flags, uses local files and runs CPU-only. These flags are not an OS network sandbox. Tested af_heart English output: 119,400 frames, 24 kHz mono PCM16, 4.975 seconds, peak 11,514 of 32,768, SHA-256 `e8e61f74612167328e488fbbd0f804685a518dbf1963e1076f9f047e96a8c99e`. No intelligibility or subjective audio review is claimed. The external runtime includes eSpeak NG native phonemization; its full distribution rights and other transitive licenses were not cleared. Neither code, runtime nor model/voice data is bundled.

## Narrative and worldbuilding

```sh
python pipelines/validate_narrative.py templates/narrative/harbor.json
```

Original reference fixture and structural checks for premise, tone, world state, distinct choices, reachability and routes to endings. These are inspired by general narrative design concepts; no third-party skill files were copied. This does not evaluate literary quality or guarantee every possible choice sequence terminates.

## Engine handoff and limitations

Godot 4.8 headless editor imported the PNG, three GLBs and speech WAV into a disposable project. A SceneTree test loaded the texture (32x32), instantiated all three PackedScenes, and loaded the AudioStreamWAV (>4.9 s). Result: `ASSET HANDOFF PASS: 1 PNG, 3 GLB, 1 WAV`.

All assets were disposable local fixtures, not committed. These bounded smoke tests are not a visual acceptance or release signoff. The adapters check pinned source HEAD, tracked cleanliness, root license hash, output bounds and exclusive output creation; they do not attest compiler binaries, untracked build files, installed dependencies or the full source tree. Only execute trusted programs and inputs: temporary directories are not security sandboxes. External licenses, output rights and model terms remain separate from the root MIT license. Windows and GUI acceptance remain pending.
