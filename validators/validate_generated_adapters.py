#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
from pathlib import Path

from validator_lib import ROOT, Finding, finish, read


def load_generator():
    path = ROOT / "adapters" / "generate_adapters.py"
    spec = importlib.util.spec_from_file_location("generate_adapters", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load adapters/generate_adapters.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ROOT = ROOT
    return module


def validate() -> list[Finding]:
    findings: list[Finding] = []
    generator_path = ROOT / "adapters" / "generate_adapters.py"
    if not generator_path.exists():
        findings.append(Finding("fail", "missing adapters/generate_adapters.py"))
        return findings
    module = load_generator()
    for rel, expected in module.expected_outputs().items():
        path = ROOT / rel
        if not path.exists():
            findings.append(Finding("fail", f"missing generated output: {rel}"))
            continue
        actual = read(path)
        if actual != expected:
            findings.append(Finding("fail", f"generated output drifted from canonical source: {rel}"))
        if not rel.endswith(".json") and "generated-by: adapters/generate_adapters.py" not in actual:
            findings.append(Finding("fail", f"generated output missing generated-by marker: {rel}"))
    opencode = ROOT / "generated" / "opencode" / "opencode.json"
    if opencode.exists():
        text = read(opencode)
        for rule in ['"*.env": "deny"', '"external_directory"', '"unknown": "deny"', '"write_possible": "ask"']:
            if rule not in text:
                findings.append(Finding("fail", f"opencode generated policy missing rule: {rule}"))
    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_generated_adapters", validate()))
