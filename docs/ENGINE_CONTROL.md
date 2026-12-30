# Bounded engine-control MCPs

The original MIT stdio adapters deliberately separate execution authority from tool arguments. The operator selects a trusted executable and, for native qualification, a new disposable output directory at configuration time. Tool calls cannot supply shell commands, paths, arbitrary engine methods or editor code. No package install, listening socket or proprietary source is included. The MCP transport uses newline-delimited JSON-RPC as described in the [MCP specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports). Only the basic initialization, ping, tools/list and tools/call surface is implemented; this is not a complete MCP SDK or sandbox.

## Bevy: verified actual engine execution

Build the headless worker externally from the registered starter (review and fetch the locked Cargo runtime beforehand):

```sh
python pipelines/create_project.py --engine bevy --output ../my-bevy-control
cd ../my-bevy-control
cargo fetch --locked
cargo build --offline --locked --no-default-features --features headless --bin gbd-bevy-control
cd ../game-builder-deluxe
python pipelines/configure_mcp.py --client claude --enable bevy-control --bevy-worker ../my-bevy-control/target/debug/gbd-bevy-control --output .local/bevy-control.json
```

Adjust the checkout path and Windows executable suffix as needed. Review the generated binding before adding it to your agent. Each MCP connection starts one separate headless Bevy App with the same ECS gameplay system as the rendered starter.

| Tool | Scope |
|---|---|
| `bevy_state` | Read current x/y and goal state |
| `bevy_move` | Apply one cardinal direction for 1–120 fixed 50 ms ticks; report actual state |
| `bevy_reset` | Reset the actual gameplay state |

A real compiled Bevy 0.18.1 worker was exercised through the generated config: initial x=-3, movement reached x=2.5500004 and goal=true, opposite movement was frozen, reset restored initial state, and invalid tick types/ranges and command injection were rejected. Worker failures stop the session rather than replaying mutations. The worker is an isolated synthetic input session: no view rendering, OS keyboard or arbitrary ECS entity editing. No new Cargo dependency was added, and the existing lockfile was unchanged. Review independent runtime licenses before distribution.

## Unity and Unreal: native qualification adapters

The generated MCPs expose only `qualification_status` and `run_qualification`. The latter executes the existing native qualification runner once per server process using the operator-selected trusted executable(s) and a new project directory. It may take minutes; configure the client timeout accordingly. It cannot attach to an existing project or automatically retry. Both fixture-executable end-to-end paths passed (Unity two stages, Unreal three); no actual editor was installed or run.

```sh
python pipelines/configure_mcp.py --client claude --enable unity-qualification --unity-editor /absolute/path/to/Unity --unity-output ../unity-qualification --output .local/unity-qualification.json
python pipelines/configure_mcp.py --client claude --enable unreal-qualification --unreal-editor /absolute/path/to/UnrealEditor-Cmd --unreal-build-tool /absolute/path/to/UnrealBuildTool --unreal-output ../unreal-qualification --output .local/unreal-qualification.json
```

Use compatible, independently licensed editor installations, native build tools and a fresh output under an existing parent. These routes are explicit batch qualification, **not live editor MCP controllers**. Do not give unknown agents a trusted-executable configuration. Existing source checkout and executable must remain trusted; the adapters are not OS-level process isolation. No third-party MCP activation is attempted.

## Upstream Unity and Unreal MCP security triage

| Candidate / exact pin | Observations | Disposition |
|---|---|---|
| [DCC Buddy Unity](https://github.com/dcc-mcp/dcc-mcp-unity/tree/e089a6b1b6ba264554625bfbad1add78c845e5e8) | Exact MIT root SHA-256 `93ba6635fa61cab17d5bfe130f02f74d30ae283011773ac21e68594f8c953228`. `bridge.py` creates a literal loopback listener via external dcc-mcp-core. `DccMcpBridge.cs` auto-connects during editor initialization outside batch/import mode, accepts an environment-supplied URL, and the hello frame carries project path/PID/session identifiers. No authentication is evident at this call site; core dependency and endpoint identity are not cleared. | External-only; require exact core pin/license, authenticated peer and project identity, loopback policy and clean disposable editor acceptance. |
| [DCC Buddy Unreal](https://github.com/dcc-mcp/dcc-mcp-unreal/tree/313058415cd82a65e6dc459b306e7efcf1fe99ae) | Exact MIT root SHA-256 `996ccdd37e61acff5617165b3b209bf9f6b5ff8736c9af6b9fe5d13ef4eb215e`. `official_mcp.py` implements loopback URL checking but uses generic urlopen (redirect/proxy handling not explicitly disabled), unbounded body read, and no explicit matching JSON-RPC reply ID at the transport call site. | Upstream bridge stays held. Original read-only protocol probe below is separately fixture-tested. |
| [Epic official Unreal MCP](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor) | Experimental editor feature in supported newer engine releases; documented loopback endpoint. The original Unreal starter targets 5.6 and does not require it. | Separate installed runtime, no raw binding or arbitrary tool calls admitted. |

No upstream code was bundled or modified. The pinned source license audit is not full dependency, asset or runtime acceptance. The previous Unity Agent Client and CoplayDev holds remain unchanged.

### Official Unreal protocol inventory

For an independently started and trusted compatible editor endpoint, after verifying the port belongs to the intended disposable editor:

```sh
python pipelines/probe_unreal_mcp.py --port 8000
```

The probe connects only to literal IPv4 loopback and /mcp, directly via HTTP (no proxy environment or redirect traversal). It initializes protocol 2025-06-18, sends the initialized notification, lists tool names without invoking them and requests session termination. It validates response IDs, bounds bodies and session IDs, disallows paginated catalogs rather than claiming a complete listing, and handles bounded JSON or single-event SSE responses. Socket timeouts are per operation, not a guaranteed total wall-clock deadline. No credential support or peer authentication is provided; loopback alone is not authorization. Fixture tests covered JSON, SSE, redirects, and incorrect response IDs. This has **not** contacted a live Unreal editor and reports authorization and tool execution as unverified.

## Reproducible regression

```sh
python -m unittest discover -s tests -v
# With the explicitly built Bevy worker on Linux/macOS shell:
GBD_TEST_BEVY_WORKER=/absolute/path/to/gbd-bevy-control python -m unittest discover -s tests -v
python pipelines/audit_licenses.py
python pipelines/bootstrap.py --strict
```

38 tests passed in the qualification environment (including the real Bevy worker and native fixture executable tests); the ordinary Python-only suite skips the real-worker test unless the environment variable is supplied. Native executable fixture orchestration is Linux-only. No live Unity or Unreal engine operation or full editor security acceptance is claimed.

## Scene contract extension

See [portable scene control](SCENE_CONTROL.md) for the verified Bevy ECS primitive controls and staged native scene planners, and [DCC Buddy shared-core screening](DCC_BUDDY_QUALIFICATION.md) for the observed unauthenticated-peer admission blocker.
