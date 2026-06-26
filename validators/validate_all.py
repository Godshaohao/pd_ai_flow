#!/usr/bin/env python3
from __future__ import annotations

import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

VALIDATORS = [
    "validate_manifest",
    "validate_context_index",
    "validate_context_budget",
    "validate_evidence_refs",
    "validate_review_decision",
    "validate_decision_log",
    "validate_skill_adapter",
    "validate_angle_review",
    "validate_parallel_workers",
    "validate_mcp_registry",
    "validate_tool_boundary",
    "validate_orchestrator_run",
    "validate_generated_adapters",
    "validate_dashboard_freshness",
]


def main() -> int:
    failures = 0
    for name in VALIDATORS:
        module = importlib.import_module(name)
        findings = module.validate()
        fails = [f for f in findings if f.level == "fail"]
        warns = [f for f in findings if f.level == "warning"]
        print(f"{name}: {'PASS' if not fails else 'FAIL'} ({len(fails)} fail, {len(warns)} warning)")
        for finding in findings:
            print(f"  [{finding.level}] {finding.message}")
        failures += len(fails)
    print(f"validate_all.py: {'PASSED' if failures == 0 else 'FAILED'}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
