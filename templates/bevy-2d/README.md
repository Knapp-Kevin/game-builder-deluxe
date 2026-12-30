# Bevy 2D starter

**Qualification:** two original Rust simulation tests passed; engine build and rendering pending. Target Bevy 0.18.1, Rust 1.89+ (edition 2024).

```sh
python pipelines/create_project.py --engine bevy --output ../my-bevy-game
cd ../my-bevy-game
cargo run
```

Use a reviewed external Cargo dependency environment. Exact top-level Bevy version is pinned; the engine dependency graph has not been locked or cleared. No crate or Bevy engine assets are bundled. Linux may require platform audio, graphics and windowing development packages for Bevy's 2D profile; Windows requires a supported Rust/graphics toolchain. See Bevy's own setup guidance.

Move green square with arrows/WASD, reach the gold block, press R to reset. Goal logs `PLAYTEST PASS`. To test movement rules without engine dependencies:

```sh
rustc --edition 2024 --test src/lib.rs -o rules-test
./rules-test
```

Use the separately qualified read-only Bevy reference MCP for API examples. This does not require or expose a running scene control service.
