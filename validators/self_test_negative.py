#!/usr/bin/env python3
from __future__ import annotations

import importlib
import os
import time
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import validator_lib


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def expect_fail(label: str, module_name: str, mutate) -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        tmp_control = tmp_root / ".agent_control"
        shutil.copytree(ROOT / ".agent_control", tmp_control)
        mutate(tmp_root, tmp_control)
        validator_lib.CONTROL = tmp_control
        module = importlib.import_module(module_name)
        if hasattr(module, "CONTROL"):
            module.CONTROL = tmp_control
        if hasattr(module, "ROOT"):
            module.ROOT = tmp_root
        findings = module.validate()
        failed = any(f.level == "fail" for f in findings)
        print(f"{label}: {'expected failure observed' if failed else 'NO FAILURE'}")
        if not failed:
            for finding in findings:
                print(f"  [{finding.level}] {finding.message}")
        return failed


def main() -> int:
    checks = [
        (
            "missing evidence id",
            "validate_evidence_refs",
            lambda _root, control: write(control / "EVIDENCE.md", (control / "EVIDENCE.md").read_text(encoding="utf-8").replace("evidence_id: E-001", "evidence_ref_removed: E-001")),
        ),
        (
            "skill suggestion written into context",
            "validate_context_index",
            lambda _root, control: write(control / "CONTEXT_INDEX.md", (control / "CONTEXT_INDEX.md").read_text(encoding="utf-8") + "\nnext_suggested_action: bad\n"),
        ),
        (
            "PASS without strong evidence",
            "validate_review_decision",
            lambda _root, control: write(control / "REVIEW_DECISION.md", (control / "REVIEW_DECISION.md").read_text(encoding="utf-8").replace("strength: strong", "strength: weak")),
        ),
        (
            "parallel multi writer",
            "validate_parallel_workers",
            lambda _root, control: write(control / "PARALLEL_GROUP_CARD.md", (control / "PARALLEL_GROUP_CARD.md").read_text(encoding="utf-8") + "\nwriter_task_id: WT-002\n"),
        ),
        (
            "write-capable MCP without approval",
            "validate_mcp_registry",
            lambda _root, control: write(control / "MCP_REGISTRY.md", (control / "MCP_REGISTRY.md").read_text(encoding="utf-8").replace("approval_required: true", "approval_required: false")),
        ),
        (
            "missing dashboard panel",
            "validate_dashboard_freshness",
            lambda root, control: (
                shutil.copytree(ROOT / "dashboard", root / "dashboard"),
                write(root / "dashboard" / "rendered" / "control_panel.html", "<html>HTML 不是事实源</html>")
            ),
        ),
        (
            "stale dashboard",
            "validate_dashboard_freshness",
            lambda root, control: (
                shutil.copytree(ROOT / "dashboard", root / "dashboard"),
                write(root / "dashboard" / "rendered" / "control_panel.html", "<html>HTML 不是事实源</html>"),
                os.utime(root / "dashboard" / "rendered" / "control_panel.html", (1, 1)),
                os.utime(control / "STATE.md", (time.time() + 10, time.time() + 10))
            ),
        ),
        (
            "generated adapter drift",
            "validate_generated_adapters",
            lambda root, control: (
                shutil.copytree(ROOT / "generated", root / "generated"),
                shutil.copytree(ROOT / "adapters", root / "adapters"),
                shutil.copytree(ROOT / ".agents", root / ".agents"),
                write(root / "AGENTS.md", (ROOT / "AGENTS.md").read_text(encoding="utf-8")),
                write(root / "generated" / "opencode" / "opencode.json", "{}\n")
            ),
        ),
    ]
    ok = True
    for label, module_name, mutate in checks:
        ok = expect_fail(label, module_name, mutate) and ok
    print(f"negative self-test: {'PASSED' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
