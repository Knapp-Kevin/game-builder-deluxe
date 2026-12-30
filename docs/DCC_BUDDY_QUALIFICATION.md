# DCC Buddy shared-core qualification

The existing DCC Buddy Unity pin locks dcc-mcp-core and dcc-mcp-server 0.22.2. The exact [core source tag](https://github.com/dcc-mcp/dcc-mcp-core/tree/696e96494ecb779b6052f0dd4bf5e90dd6bf324b) was cloned externally at commit 696e96494ecb779b6052f0dd4bf5e90dd6bf324b, committed 2026-11-28. The controlling LICENSE is MIT, Copyright (c) 2024 Hal, SHA-256 b497f43f3f2affae408c4926dfcef62b5725e231a2976f2f24ee4aa3f2e152a7. NOTICE and THIRD_PARTY_NOTICES.txt distinguish dependencies and release notices; the source tree carries SPDX reference license texts, including licenses outside our redistribution allowlist. This is a source-license finding, not clearance of published binaries, native dependencies, release archive assets or complete transitive graph. No core Gitlink, wheel, binary, package or source copied into this repo.

## Observed bridge blocker

The inspected exact Python bridge starts websockets.serve with the chosen host and port, but no explicit origin or authentication enforcement at that call. A hello frame creates a bridge session from peer-supplied identity fields and marks the connection connected. The inspected implementation does bind responses to the originating websocket; that is useful but does not authenticate the original peer.

The original [isolated screening probe](../pipelines/probe_dcc_buddy.py) ran in this environment using existing websockets 16.0 (the upstream Unity lock for newer Python specifies 16.1.1; the exact packaged runtime is not claimed). It started only the pinned core source's Python bridge on a fresh ephemeral IPv4 loopback port; no Unity, Unreal or other actual host running. A local synthetic client with no credential and an unrelated fixture Origin was acknowledged with hello_ack. The bridge was shut down. See [probe receipt](evidence/dcc-buddy-probe.json).

```sh
git clone --branch v0.22.2 --depth 1 https://github.com/dcc-mcp/dcc-mcp-core.git ../dcc-mcp-core
python pipelines/probe_dcc_buddy.py --trusted-checkout ../dcc-mcp-core
```

The probe requires already available Python/websockets dependencies, a trusted clean exact checkout, and performs no dependency installation. It deliberately reports held, not a pass for deployment.

## Admission verdict: held

Require authentication of both peer and exact approved project identity, explicit origin policy, rejection of unauthorized/replayed handshakes, constrained method and write scope, then editor integration tests in a disposable project. The shared dependency cannot be promoted on MIT root status alone. Neither DCC Buddy Unity nor Unreal nor the published core/server binary is admitted or enabled. Existing pinned references and other upstream holds unchanged. The original cross-engine scene contract provides a separate bounded implementation that does not depend on DCC Buddy.

## Historical source admission is not runtime acceptance

The [component register](COMPONENT_ADMISSION.md#focused-licensing-blocker-resolution-2026-12-29) records media-free MIT source pins for Blender v0.1.25 and Core v0.10.0. They are reference-only, not compatible runtime partners (Blender requires Core >=0.19.17). The newer candidates, Unity/Unreal bridge holds, dependency audits and negative authentication result above remain unchanged.
