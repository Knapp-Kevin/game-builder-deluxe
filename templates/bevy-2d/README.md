# Bevy 2D starter

**Qualification:** two Rust rule tests, real headless Bevy ECS gameplay, and graphical starter Cargo compile check passed. Visual rendering and physical keyboard input remain pending. Target Bevy 0.18.1, Rust 1.89+ (edition 2024).

```sh
python pipelines/create_project.py --engine bevy --output ../my-bevy-game
cd ../my-bevy-game
cargo fetch --locked
cargo run --locked --bin gbd-bevy-starter
```

Review external Cargo dependencies before fetching. The lock pins the runtime dependency graph; no crate source or engine assets are bundled. Linux needs supported X11 and graphics libraries; Windows needs a supported Rust/graphics toolchain. See Bevy's setup guidance.

Move the green square with arrows/WASD, reach the gold block, press R to reset. Goal logs `PLAYTEST PASS`. The headless smoke runs the same ECS systems with deterministic keyboard resources and time:

```sh
cargo run --offline --locked --no-default-features --features headless --bin gbd-bevy-smoke
cargo check --offline --locked --bin gbd-bevy-starter
```

See the [native qualification runner](https://github.com/Knapp-Kevin/game-builder-deluxe/blob/main/docs/NATIVE_ENGINE_QUALIFICATION.md) for evidence and the separately qualified read-only Bevy reference MCP for API examples. This is not a running scene control service.

## Headless agent controls

Build `cargo build --offline --locked --no-default-features --features headless --bin gbd-bevy-control` and configure the original [Bevy control MCP](https://github.com/Knapp-Kevin/game-builder-deluxe/blob/main/docs/ENGINE_CONTROL.md) with the resulting trusted executable. It runs an isolated headless ECS session, not the graphical application.
