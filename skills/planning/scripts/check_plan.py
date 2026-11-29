"""Check the declared dependencies and requirement coverage of a JSON plan."""

import argparse
import json
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


class InvalidPlan(ValueError):
    pass


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise InvalidPlan(f"Duplicate JSON key: {key!r}")
        obj[key] = value
    return obj


def fields(value, expected, where):
    if not isinstance(value, dict):
        raise InvalidPlan(f"{where}: expected an object")
    missing = expected - value.keys()
    extra = value.keys() - expected
    if missing or extra:
        raise InvalidPlan(f"{where}: missing {sorted(missing)}, unexpected {sorted(extra)}")


def label(value, where):
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise InvalidPlan(f"{where}: expected nonempty text without edge spaces")
    return value


def sequence(value, where, *, nonempty=False):
    if not isinstance(value, list) or (nonempty and not value):
        raise InvalidPlan(f"{where}: expected {'a nonempty list' if nonempty else 'a list'}")
    return value


def names(value, where):
    items = [label(item, where) for item in sequence(value, where)]
    if len(set(items)) != len(items):
        raise InvalidPlan(f"{where}: duplicate entries")
    return set(items)


def require_known(requested, known, where):
    missing = requested - known
    if missing:
        raise InvalidPlan(f"{where}: {', '.join(sorted(missing))}")


def check(plan):
    fields(plan, {"goal", "requirements", "initial", "steps"}, "plan")
    label(plan["goal"], "goal")
    requirements = plan["requirements"]
    if not isinstance(requirements, dict) or not requirements:
        raise InvalidPlan("requirements: expected a nonempty ID-to-description object")
    for key, description in requirements.items():
        label(key, "requirement ID")
        label(description, key)
    required = set(requirements)
    initial = names(plan["initial"], "initial")
    steps = {}
    covered = set()

    for step in sequence(plan["steps"], "steps", nonempty=True):
        fields(step, {"id", "action", "after", "needs", "produces", "checks"}, "step")
        key = label(step["id"], "step ID")
        if key in steps:
            raise InvalidPlan(f"Duplicate step ID: {key}")
        label(step["action"], f"{key}.action")
        steps[key] = {field: names(step[field], f"{key}.{field}")
                      for field in ("after", "needs", "produces")}
        for item in sequence(step["checks"], f"{key}.checks", nonempty=True):
            fields(item, {"expect", "covers"}, f"{key}.checks")
            label(item["expect"], f"{key}.expect")
            covers = names(item["covers"], f"{key}.covers")
            require_known(covers, required, f"{key}: unknown requirement")
            covered.update(covers)

    graph = {key: step["after"] for key, step in steps.items()}
    for key, parents in graph.items():
        require_known(parents, set(steps), f"{key}: unknown predecessor")
    try:
        order = list(TopologicalSorter(graph).static_order())
    except CycleError as exc:
        raise InvalidPlan("Dependency cycle: " + " -> ".join(exc.args[1])) from exc

    available_after = {}
    for key in order:
        available = initial.copy()
        for parent in graph[key]:
            available.update(available_after[parent])
        step = steps[key]
        require_known(step["needs"], available, f"{key}: missing input on prerequisite path")
        available_after[key] = available | step["produces"]

    require_known(required, covered, "Requirements without a linked check")
    return len(steps), len(required)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="UTF-8 JSON plan")
    args = parser.parse_args()
    try:
        with args.plan.open(encoding="utf-8") as stream:
            plan = json.load(stream, object_pairs_hook=unique_object)
        steps, requirements = check(plan)
    except (OSError, ValueError) as exc:
        print(f"Invalid plan: {exc}", file=sys.stderr)
        return 1
    print(f"Structure OK: {steps} steps, {requirements} requirements with linked checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
