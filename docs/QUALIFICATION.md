# Initial qualification

Local environment: Linux, Python 3.12.16, Node 24.24.0, Godot 4.8 stable. No API keys or provider calls.

| Gate | Result / observed evidence |
|---|---|
| Fresh recursive clone of original PR | PASS: all eleven original Gitlinks checked out at exact pins; subsequent scan found two incompatible nested license sets, removed from candidate |
| Root and nested source notices | PASS: eight remaining Gitlinks, exact source pins/notices, isolated nested licenses, no tracked GPL/AGPL declarations detected; full dependency coverage remains open |
| Incompatible sources | Unity vendor Asset Store Tools license is Unity Companion/Package Distribution; Unreal bridge includes ReSID GPL source. Both excluded from external/. Follow-up audit also removed Ludo CLI: CC0 fixtures outside the explicit allowlist and WebP test data with no upstream LICENSE |
| Godot MCP build | npm ci with lifecycle scripts disabled; explicit build succeeded from checked-out 1209744fad78f3998f98c7394fd0f6ef50da5281 |
| MCP clients | Claude, Codex and Cursor snippets generated; direct stdio handshake returned protocol 2024-11-05, 14 tools and actual Godot version 4.8.stable.official.6b1d9928d |
| Dependency rights | Godot lockfile declares MIT, ISC and Apache-2.0 packages. Installed separately for testing, not shipped in the Git tree. Full artifact-license and all other dependency audits NOT_RUN |
| MCP scene wiring | PASS: copied the 2D template to a disposable directory, retrieved project info, created a scene, added a Sprite2D node, checked saved source and launched it headlessly. Upstream requires project-relative scene path without res:// for add_node; initial attempt with res:// failed. |
| Starter projects | All three Godot projects returned PLAYTEST PASS and zero status using --headless -- --smoke; checks scripted movement and goal detection |
| Asset validation | Five unit tests passed; actual 32×32 RGBA sprite and Blender-exported cube GLB (12 triangles) both validated; CRC/truncation/alpha/budget failures checked |
| Human playability and full visual QA | NOT_RUN; headless tests are not interactive player acceptance |
| Other MCP engines, external SaaS/API and local voice/3D generation | NOT_RUN; no service credentials, Unity or native Sculta runtime qualified |
| README | Repository README Architect 1.0.0, Skillz source 994c1d3ca0a1d207b29026a148b175ae70f14434. Gold selected; original banner authorized and rendered. Skillz checker: zero local blockers, six anchors and 14 local files resolved; nine directory and three external link destinations not covered by checker. git diff --check passed. Independent reader success and rendered GitHub page remain NOT_RUN. |
| Final release / merge | Maintainer authorized progressive development baseline on main; full product, transitive dependency and independent reader qualification remain separate acceptance gates. No release claim. |

## Reproduction

From the candidate branch, run `python pipelines/bootstrap.py --strict`, `python pipelines/audit_licenses.py` and `python -m unittest discover -s tests -v`. Follow README for MCP build and handshake. Run `godot --headless --path templates/2d-top-down -- --smoke`, then repeat for hd-2d and 3d-prototype.

## README provenance

Banner: `docs/assets/banner.svg`, original vector geometry created for this project after owner authorization, MIT root, SHA-256 `73767326dd73343fa91f4d2fe63396fe0b89dcba7d1ccc163afdb652cad9f083`; informative alt text in README. Replace only with owner-approved project-specific identity. Inkscape raster render inspected locally. Badges state root MIT and Godot 4 prototype, link to LICENSE and actual template; no CI status or release claims.

Prior README was a manually authored scaffold, no generated markers or formatter configuration in root tree. Preservation: introduction/status retained in opening; bootstrap retained in Quick start; MCP instructions superseded by local pinned builds in Connect your agent; validator claims updated for new checks; licensing retained in Licensing and contribution; reproducibility and outstanding limits retained in Architecture and verification and this evidence document. No direct main push or branch policy bypass.

## Progressive qualification follow-up

See [external adapter evidence](EXTERNAL_ADAPTERS.md) for Linux Pixelorama, Sculta and Kokoro runtime tests and Godot asset import, plus the original narrative validator. These routes remain external-only and are not a release signoff.

## Engine qualification follow-up

See [engine qualification](ENGINE_QUALIFICATION.md) for the admitted read-only Bevy MCP, the contained Three.js build/handshake, Unity static audit and held runtime gates.

## Multi-engine starter expansion

See [engine coverage and verification](ENGINE_STARTERS.md): Phaser and Three.js browser playtests, Bevy Rust tests, Unity/Unreal source starters and official Unreal skills. Native editor acceptance remains pending.

## Native engine qualification

See [native engine qualification](NATIVE_ENGINE_QUALIFICATION.md) for Bevy ECS execution, graphical compile checks and the implemented Unity/Unreal qualification runner. Native Unity and Unreal editor execution remains pending.

## Repeatable existing Godot workflow (2026-12-31)

See [workflow reproduction](WORKFLOW_REPRODUCTION.md) for two independent runs of existing original workflow steps, exact input/source hashes, six smoke tests and ten negative cases. No new runtime activation or feature development.

## Five-priority production qualification (2026-12-31)

See [production qualification](PRODUCTION_QUALIFICATION.md) for two independent repeatable existing-route tests of original UV, four-map material bake, bounded two-bone retarget, 180-tick movement replay and commit-pinned source ZIP with extracted Godot smoke. No new runtime or feature.

## North Star reassessment (2026-12-31)

See [remaining-gap priorities and bounded input/data-pack evidence](NORTH_STAR_QUALIFICATION.md). Existing Godot engine only; no native platform-executable, graphical/human playtest, upstream benchmark or accessibility acceptance.

## Godot PCK, input/restart and performance follow-up (2026-12-31)

See [Godot closure qualification](GODOT_CLOSURE_QUALIFICATION.md): measured unassigned node-ID drift, one serialization-only metadata fix, byte-identical clean PCKs and launch, bounded synthetic input/restart and original seeded headless physics/navigation workload baselines. Historical negative evidence preserved. Physical-device, persistent checkpoint, target frame-time, native platform-executable and complete game acceptance remain open. No new runtime or upstream source admission.

## Godot delivery and state recovery (2026-12-31)

See [delivery and recovery qualification](GODOT_DELIVERY_RECOVERY.md): original isolated JSON checkpoint and malformed-state fallback, process interruption before/after atomic rename, and reproducible single-file Linux x86-64 custom-template export. Physical-device review, production save integration, official release-template, clean-machine, release/signing and full-game acceptance remain open. No production changes, binary redistribution or source admission.

## Official release and representative gameplay qualification (2026-12-31)

See [official release and performance](GODOT_RELEASE_PERFORMANCE.md): verified matching official Godot 4.8 template, 2/2 byte-identical one-file Linux x86-64 2D exports and standalone headless smoke, six integrated arena workload repetitions (32/128 actors, 2,160 measured ticks). Raw timing outliers retained. No clean-machine/other-platform, physical/human, rendered frame-time, production persistence or complete-game acceptance. No production changes or binary redistribution. [Active-build readiness](ACTIVE_BUILD_READINESS.md) is an evidence-scoped reference assessment.
