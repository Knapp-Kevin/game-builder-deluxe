# Unified agent routing and pipeline contract

Use the pinned manifest as the authority. Fail closed on unknown licenses or absent runtime tools. No agent may silently install packages, spend API credits, execute untrusted code, or claim a playtest passed without logs.

1. **Concept and layout:** Plan engine, genre, controls, world scale, content provenance, acceptance criteria and budgets in a project plan before art generation. The historical Apache-2.0 gamedev router is an isolated pinned source reference; do not install or activate it without separate approval.
2. **2D art and cleanup:** Consult `external/agent-sprite-forge` for sprite/maps workflow; when available, use `external/aseprite-mcp` to perform pixel-level editing. Keep prompts, input ownership, transparency, dimensions and animation metadata. Run `python pipelines/validate_assets.py <asset-folder> --require-alpha`.
3. **3D creation and cleanup:** Optional BYOK asset generator with user-supplied keys, then independent Blender binary plus `external/blender-skills` / `external/blender-open-mcp`. Review topology, LOD, UV, rig, textures, GLB export and triangle budget. Never copy GPL Blender or `ahujasid/mcp-for-blender` source into this repo.
4. **Engine wiring:** Select exactly one target using `python pipelines/create_project.py --list`; materialize an independent project from the registered starter. See [engine coverage](docs/ENGINE_STARTERS.md). Phaser and Three.js use original source-first browser routes; keep dependencies in the new project. Unreal has a pinned MIT Epic skill reference, not a bundled engine or enabled live bridge. Godot: `external/godot-mcp`. Unity: external-only, held pending editor and security acceptance; do not bundle the Unity MCP source. Three.js DevTools is source-reference only until authenticated loopback containment passes. Bevy: use the original `bevy-reference` MCP with an explicit approved examples directory; raw Bevy Buddy is held. Reference lookup is **not** scene control. See [engine qualification](docs/ENGINE_QUALIFICATION.md). Unreal audio bridge is external-only (vendored GPL ReSID) and not a full engine controller.
5. **Playtest:** Run a supported engine's build/headless or interactive smoke tests; capture version, commands, exit status, logs, screenshots and gameplay assertions. Headless rendering and captured images are not automatically proof of playability. Human review is required where automation lacks evidence.
6. **Handoff:** Produce an asset manifest with attribution, source rights, engine project path, reproducer, validation results, unresolved defects and optional manual tests. No success claim without evidence.

Secrets must remain in a local credential store/environment, never templates or committed MCP configs. User must opt into BYOK network/API charges. Third-party engine and renderer licenses remain separate. Upgrade each pinned Gitlink only after re-reading its exact LICENSE and checking its new dependency/vendor tree.

## Additional method routing

Consult [the qualification queue](docs/ADDITIONAL_RESEARCH.md) for source-reviewed Skillz methods and proposed alternatives. Use narrative/worldbuilding and game-design methods during planning; sprite alignment and engine architecture methods during implementation; sound-design and interactive-fiction review methods during playtest. Historical reference-only/rejected statuses must be respected. Use [external adapters](docs/EXTERNAL_ADAPTERS.md) for Pixelorama sprite exports, Sculta procedural geometry and Kokoro original NPC dialogue. These are manually installed opt-in processes, never bundled or auto-enabled. Validate narrative plans with `pipelines/validate_narrative.py`. Sculta MCP has a bounded handshake/eval smoke test; configure manually with an explicit project root. No automatic downloads or promotion based on stars.

For native starter qualification, use `pipelines/qualify_engine.py` with explicit trusted local executables and a new external directory. See [native qualification](docs/NATIVE_ENGINE_QUALIFICATION.md). Do not treat runner tests, static compilation, ECS simulation or headless smoke as visual/physical-input acceptance.

Use [engine-control MCPs](docs/ENGINE_CONTROL.md) for bounded Bevy headless state, movement and reset, and pre-authorized Unity/Unreal qualification jobs. The native jobs have a fixed target, executable and new output; never represent fixture acceptance as live editor acceptance or enable an upstream bridge based solely on an inventory handshake.

Use the [portable scene contract](docs/SCENE_CONTROL.md) for shared primitive operations. Bevy manipulates live isolated ECS entities; Unity/Unreal manipulate staged plans until separately qualified editor import. Do not claim identical rendering or promote held DCC Buddy bridges.

## Capability-first external referral

Consult the [external referral guide](docs/EXTERNAL_REFERRALS.md) before proposing a separately licensed route. Separate recommendation from admission. When a known upstream tool demonstrably better satisfies a project requirement, explain the differentiated benefit and cite its official repository/docs, controlling license or terms, version and authorized acquisition/use channel. Apache-2.0/BSD-3-Clause remain permissive but isolated under this repository's policy; GPL, mixed-license and proprietary tools can be legitimate separate runtimes or services only when their applicable rights and prerequisites are established. Prefer qualified permitted routes; offer a compatible alternative when the external route is unavailable.

For separately licensed tools, refer the user to official installation, purchase, BYOK or documented external-process workflows. Require appropriate user authorization before installation, execution, credentials, data transfer or charges; honor all license, asset, security and distribution constraints. Do not infer rights from a link or use a referral to evade a held or rejected decision. When provenance/security is unresolved, label reference-only evaluation and hold execution/redistribution until separately cleared. Preserve the strict admission allowlist and feature freeze; referral does not install, bind or enable anything.

## Current discovery and feature boundary (owner directive)

Owner-approved December 31, 2026: resume targeted discovery of differentiated game-development capabilities and incorporate eligible exact-license-verified source. Feature development, new scene operations, runtime activation and engine-control expansion remain paused. Do not reference beneficiary projects as components, fixtures or dependencies. Source-only reference Gitlinks do not authorize installing skills, running upstream scripts, loading agent hooks or activating MCP endpoints. Preserve historical rejected-method decisions and separate license admission from runtime qualification.

Keep `external/` MIT-only; `isolated/` is reserved for explicitly documented Apache-2.0/BSD-3-Clause inert source references, never runtime MCP entries. The separate `isolated-source-packages.lock.json` records inert Apache-2.0/BSD-3-Clause source subtrees only; never auto-fetch, install, import or bind these references. Agent Game Forge and the gamedev router are reference-only and do not introduce IDE integration or automatic routing.

<!-- BEGIN QORTARA GOVERNANCE: managed by qortara repository init -->
## Qortara governance for Claude

Read AGENTS.md at the repository root first and apply its Qortara governed-work
routing together with existing Claude instructions. Follow the accepted
GOVERNANCE.md, SECURITY.md, architecture entrypoint, and Qortara lifecycle
checks, routed by AGENTS.md's host-capability routing: the native CLI is
optional, partial evidence is never a pass, and a gate with no equivalent path
holds only the operation that depends on it. Do not bypass a failing check,
claim owner approval, or edit .qortara/ history by hand. Stop on conflicting
instructions or unverified authority; request the authorized owner's
resolution. Record NOT_ESTABLISHED owner policy as an open owner action and
continue only work that does not depend on it.
For principal-dependent work, follow AGENTS.md's canonical owner-register
identity mapping before claiming an enrolled agent or independent reviewer.
Claude's model, account, session and role labels are not a protected host
binding. Report AGENT_PRINCIPAL_NOT_ESTABLISHED if independently verified
principal evidence is absent; do not silently replace the repository owner's
identity contract. Existing host-authorized ordinary work retains its own
separate governance and admission checks.
Claude instructions are guidance, not a substitute for runtime enforcement.
<!-- END QORTARA GOVERNANCE -->
