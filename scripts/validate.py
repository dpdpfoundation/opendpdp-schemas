#!/usr/bin/env python3
"""Validate every OpenDPDP schema and example.

- Each schema must be a valid JSON Schema 2020-12 document.
- Each file in examples/valid/<schema>[.<label>].json must validate.
- Each file in examples/invalid/<schema>.<label>.json must FAIL validation.

Usage: python scripts/validate.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas"
EXAMPLES = ROOT / "examples"


def load_registry() -> tuple[Registry, dict[str, dict]]:
    by_name: dict[str, dict] = {}
    registry = Registry()
    for path in sorted(SCHEMAS.glob("*.schema.json")):
        doc = json.loads(path.read_text())
        Draft202012Validator.check_schema(doc)
        by_name[path.name.removesuffix(".schema.json")] = doc
        registry = registry.with_resource(doc["$id"], Resource.from_contents(doc))
    return registry, by_name


def validator_for(name: str, registry: Registry, by_name: dict[str, dict]) -> Draft202012Validator:
    return Draft202012Validator(by_name[name], registry=registry, format_checker=FormatChecker())


def main() -> int:
    registry, by_name = load_registry()
    failures = 0
    print(f"{len(by_name)} schemas are valid JSON Schema 2020-12")
    for path in sorted((EXAMPLES / "valid").glob("*.json")):
        name = path.name.split(".")[0]
        errors = sorted(validator_for(name, registry, by_name).iter_errors(json.loads(path.read_text())), key=str)
        if errors:
            failures += 1
            print(f"FAIL valid/{path.name}:")
            for e in errors[:5]:
                print(f"   - {'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}")
        else:
            print(f"ok   valid/{path.name}")
    for path in sorted((EXAMPLES / "invalid").glob("*.json")):
        name = path.name.split(".")[0]
        errors = list(validator_for(name, registry, by_name).iter_errors(json.loads(path.read_text())))
        if errors:
            print(f"ok   invalid/{path.name} rejected ({errors[0].message[:70]})")
        else:
            failures += 1
            print(f"FAIL invalid/{path.name} was accepted but should be rejected")
    covered = {p.name.split(".")[0] for p in (EXAMPLES / "valid").glob("*.json")}
    missing = sorted(set(by_name) - covered - {"common"})
    if missing:
        failures += 1
        print("FAIL schemas without a valid example:", ", ".join(missing))
    print("\nRESULT:", "PASS" if failures == 0 else f"{failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
