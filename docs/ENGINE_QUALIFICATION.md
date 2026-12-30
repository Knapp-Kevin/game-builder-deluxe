# Engine qualification round

Date: 2026-12-29. This is a bounded qualification record, not a full multi-engine release signoff. No added Gitlinks, package archives, dependency trees, Unity DLLs or engine source are distributed.

## Bevy: admitted read-only reference route

The original upstream Bevy Buddy pin `3d15fab741fad184b321070e0f2cab5110e0910f` has an MIT root LICENSE (SHA-256 `99540e8ded3b4f12f66197419ff8113591f36fe6c63dd04f1419706d6d33809b`). Its example read and absolute-path tools accept unchecked user-supplied paths without a containment guarantee. The lockfile also includes ISC dependencies, outside this repository's strict bundling allowlist. Installation in a separate checkout failed fetching a locked dependency from an upstream-configured mirror (ECONNRESET); no upstream runtime pass is claimed. Keep the Gitlink as a source reference, not an enabled server.

Instead, the original stdlib-only [Bevy reference MCP](../pipelines/bevy_reference_mcp.py) provides two read-only tools: list Rust examples and read a bounded relative Rust example path. No package install, arbitrary shell, network listener or engine control. Require an explicitly chosen trusted, immutable examples folder. Reject traversal, absolute paths, symlinks, non-Rust files and oversized input/output files. This is a path-level guard, not OS-level isolation from concurrent filesystem mutation.

The test used [Bevy v0.18.1](https://github.com/bevyengine/bevy/tree/f667c282dad2c1419afb5836ded22a3ec263970e), with its exact [LICENSE-MIT](https://github.com/bevyengine/bevy/blob/f667c282dad2c1419afb5836ded22a3ec263970e/LICENSE-MIT) (SHA-256 `508a77d2e7b51d98adeed32648ad124b7b30241a8e70b2e72c99f92d8e5874d1`) and [LICENSE-APACHE](https://github.com/bevyengine/bevy/blob/f667c282dad2c1419afb5836ded22a3ec263970e/LICENSE-APACHE) (SHA-256 `a6cba85bc92e0cff7a450b1d873c0eaa2e9fc96bf472df0247a26bec77bf3ff9`) inspected. The engine is dual MIT/Apache-2.0; only an external examples checkout was used, no Bevy assets, engine code or dependencies copied. Full engine/asset rights were not audited. Use the pin as a reference, not as a mandatory version for every project.

```sh
git clone --branch v0.18.1 --depth 1 https://github.com/bevyengine/bevy.git ../bevy
git -C ../bevy rev-parse HEAD
python pipelines/configure_mcp.py --client claude --enable bevy-reference --bevy-examples ../bevy/examples --output .local/bevy.mcp.json
```

Check HEAD matches the pin above and review the source before enabling. The same generator supports Cursor and Codex. Generated Claude binding initialized over stdio, listed two tools, enumerated 375 actual Rust examples and read `2d/2d_shapes.rs` (7027 characters). Unit tests include path escapes, symlink (where supported), size guard, malformed call, config-generated stdio and held route rejection. This does not run a Bevy game or assert rendering, input or ECS execution.

## Three.js DevTools: build and contained handshake passed; runtime held

Pinned `8151443ce29226096edac93d251ceff481111de0`; exact MIT LICENSE (SHA-256 `e243b944a16538d3170465aea3636fab6d19c9516eef6b2734b4762b73bd5124`). Lockfile metadata includes 12 ISC and one BSD-2-Clause entries outside the strict bundling allowlist (including dev dependencies). The actual installed inherits LICENSE was read and is ISC. The dependency install/build was conducted outside the orchestrator checkout with Node 24.24.0, npm 11.21.3, `npm ci --ignore-scripts --no-audit --no-fund` and `npm run build`; build succeeded.

A controlled test preloaded a temporary test-only Node listener override enforcing 127.0.0.1, used `BROWSER=none` and a disposable loopback target without an app. Initialization returned v0.5.0; tools/list returned 69 tools; bridge_status truthfully reported NOT connected. The process was terminated. This was not an unmodified deployment or browser scene acceptance test; the temporary override is not a production mitigation or committed adapter.

Source inspection of `src/bridge/server.ts` found a listener without explicit loopback host and an unauthenticated WebSocket upgrade. Connection tools can also change proxy targets. Do not enable the unmodified server on a workstation or shared host. Required next: explicit loopback binding, per-session authenticated bridge and origin validation, constrained target, then test actual original Three.js scene inspection and mutation with a clean browser. The config generator rejects `--enable threejs` until these gates are resolved. Source remains an audited Gitlink; no installed dependencies distributed.

## Unity: external-only, editor acceptance held

[Unity Agent Client](https://github.com/nuskey8/UnityAgentClient/tree/e1ae59b57256c40958811a6e03e6c5cd6bac0f07) exact root LICENSE is MIT (SHA-256 `3811d4cdbd6a638d3039f6be8c20ba40fe5b387edc1069e3f085b7d44124aaf9`); the repo includes vendored NuGet DLLs, a dependency manifest with Unity packages and an AgentClientProtocol nuspec declaring MIT, not an accompanying exact LICENSE for that DLL. Microsoft dependency notices exist; binary provenance and complete nested terms not cleared. No Gitlink or redistributable copy.

The pinned `Assets/UnityAgentClient/Editor/BuiltinMcpServer.cs` starts an HTTP listener on editor load at localhost:57123, adds wildcard CORS and exposes a console-log tool without authentication. That endpoint is a custom HTTP tool interface, not demonstrated standards-compliant stdio or Streamable HTTP MCP, and offers no general scene mutation API. The editor extension's ACP functionality is separate. This is not a substitute for full Unity engine control. Do not auto-install or enable. Original CoplayDev Unity MCP remains external-only per its nested Unity-specific terms.

Unity Editor is absent on this host. Next qualify a separately installed, operator-approved Unity editor/controller with authenticated local access, a clean disposable project, non-sensitive console logs, actual scene write/readback, playmode test and shutdown. No Unity editor connection or license acceptance claimed.

## Follow-up: bounded engine controls

See [engine-control qualification](ENGINE_CONTROL.md) for the original Bevy ECS control MCP, Unity/Unreal disposable qualification MCPs, and Unreal official protocol inventory probe. The previous upstream holds remain in force.
