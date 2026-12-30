# Orchestrator architecture

Accountable owner: Kevin Knapp, as recorded in the [maintainer roster](../../MAINTAINERS.md). This page documents the current source-grounded architecture and routes to existing detailed contracts; it does not approve new architecture.

## Boundaries and existing contracts

- Registry: [manifest.json](../../manifest.json) defines admission, MCP and starter entries. The [component register](../COMPONENT_ADMISSION.md), [license notices](../../THIRD_PARTY_NOTICES.md), [MIT scope lock](../../source-packages.lock.json) and [isolated scope lock](../../isolated-source-packages.lock.json) delimit exact source references. The [license audit](../../pipelines/audit_licenses.py) is the offline evidence gate.
- Workflow: [agent instructions](../../AGENTS.md) route concept, assets, engine integration and playtest; [bootstrap](../../pipelines/bootstrap.py), [MCP configuration](../../pipelines/configure_mcp.py) and asset validation operate on explicit user inputs. No silent installation or activation.
- Engine boundaries: [starter contract](../ENGINE_STARTERS.md), [native qualification](../NATIVE_ENGINE_QUALIFICATION.md), [engine control](../ENGINE_CONTROL.md), [scene contract](../SCENE_CONTROL.md). Bevy ECS is separate from Unity/Unreal staged plans; native visual/editor acceptance remains pending where the evidence says so.
- External creative routes: [external adapters](../EXTERNAL_ADAPTERS.md) preserve independent runtime and asset rights. Source admission does not mean runtime approval.

## Verification

From the root, run `python pipelines/audit_licenses.py`, `python pipelines/bootstrap.py --strict` and `python -m unittest discover -s tests -q`. Local availability of native tools limits the tests performed; the [qualification register](../QUALIFICATION.md) is the existing acceptance evidence, not a guarantee of end-to-end generation.

No accepted ADRs were observed in the tracked tree. The owner is confirmed; authenticated agent bindings, independent review decisions and native governance checks are not established; see [governance actions](../repository-preparation.md).
