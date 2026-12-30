#!/usr/bin/env python3
"""Validate an original finite choice graph, explicit state changes and tone metadata."""
import argparse
import json
from pathlib import Path


def validate(plan):
    nodes = plan.get("nodes")
    state = plan.get("state")
    start = plan.get("start")
    tone = plan.get("tone")
    if not isinstance(nodes, dict) or not nodes or len(nodes) > 1000 or start not in nodes:
        raise ValueError("Invalid or oversized narrative graph")
    if not isinstance(state, dict) or not all(isinstance(k, str) and type(v) in (bool, int, str) for k, v in state.items()):
        raise ValueError("State must declare primitive named variables")
    if not isinstance(plan.get("premise"), str) or not plan["premise"].strip():
        raise ValueError("World premise required")
    if not isinstance(tone, dict) or not isinstance(tone.get("intent"), str) or not tone["intent"].strip() or not isinstance(tone.get("boundaries"), list) or not all(isinstance(x, str) and x.strip() for x in tone["boundaries"]):
        raise ValueError("Explicit tone intent and content boundaries required")
    edges = {}
    terminals = set()
    for key, node in nodes.items():
        if not isinstance(node, dict) or not isinstance(node.get("text"), str) or not node["text"].strip() or not isinstance(node.get("choices"), list):
            raise ValueError(f"Invalid narrative node: {key}")
        labels, outcomes, targets = set(), set(), set()
        for choice in node["choices"]:
            if not isinstance(choice, dict):
                raise ValueError("Invalid choice")
            label, target, effects = choice.get("label"), choice.get("target"), choice.get("effects")
            if not isinstance(label, str) or not label.strip() or label.casefold().strip() in labels or not isinstance(target, str) or target not in nodes or not isinstance(effects, dict):
                raise ValueError(f"Invalid choice at {key}")
            if any(k not in state or type(v) is not type(state[k]) for k, v in effects.items()):
                raise ValueError(f"Undeclared or incompatible state effect at {key}")
            signature = (target, json.dumps(effects, sort_keys=True))
            if signature in outcomes:
                raise ValueError(f"Indistinguishable choice outcomes at {key}")
            labels.add(label.casefold().strip()); outcomes.add(signature); targets.add(target)
        edges[key] = targets
        if not targets:
            terminals.add(key)
    reachable, pending = set(), [start]
    while pending:
        item = pending.pop()
        if item not in reachable:
            reachable.add(item); pending.extend(edges[item] - reachable)
    if reachable != set(nodes):
        raise ValueError("Unreachable narrative nodes")
    can_end = set(terminals)
    while True:
        next_set = can_end | {k for k, v in edges.items() if v & can_end}
        if next_set == can_end:
            break
        can_end = next_set
    if reachable - can_end:
        raise ValueError("Reachable path has no route to an ending")
    return {"nodes": len(nodes), "endings": len(terminals), "choices": sum(len(n["choices"]) for n in nodes.values()), "state_variables": len(state)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan", type=Path)
    a = p.parse_args()
    try:
        print(json.dumps(validate(json.loads(a.plan.read_text(encoding="utf-8"))), indent=2))
    except (ValueError, TypeError, OSError) as exc:
        p.exit(1, f"Narrative validation failed: {exc}\n")


if __name__ == "__main__":
    main()
