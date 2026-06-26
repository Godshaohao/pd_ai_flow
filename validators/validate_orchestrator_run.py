#!/usr/bin/env python3
from __future__ import annotations

from validator_lib import ROOT, Finding, finish, load_control, read


def validate() -> list[Finding]:
    findings: list[Finding] = []
    protocol = ROOT / "protocol" / "ORCHESTRATOR_PROTOCOL.md"
    loop = ROOT / "orchestrator" / "agent_loop.py"
    manifest = ROOT / "orchestrator" / "run_manifest.yaml"
    record_file = ROOT / "orchestrator" / "run_record.yaml"
    for path in [protocol, loop, manifest, record_file]:
        if not path.exists():
            findings.append(Finding("fail", f"missing orchestrator file: {path.relative_to(ROOT).as_posix()}"))
    if not protocol.exists():
        return findings
    protocol_text = read(protocol)
    for stage in ["O0", "O1", "O2", "O3", "O4", "O5"]:
        if stage not in protocol_text:
            findings.append(Finding("fail", f"ORCHESTRATOR_PROTOCOL missing stage {stage}"))
    loop_text = read(loop) if loop.exists() else ""
    for guard in ["approve protected", "allowed_commands", "artifact router", "dashboard"]:
        if guard not in loop_text:
            findings.append(Finding("fail", f"agent_loop.py missing orchestrator guard/capability marker: {guard}"))
    record = load_control("ORCHESTRATOR_RUN_RECORD.md", findings)
    if "forbidden_actions_checked:" not in record:
        findings.append(Finding("fail", "ORCHESTRATOR_RUN_RECORD.md must record forbidden_actions_checked"))
    if "approve protected action" not in record:
        findings.append(Finding("fail", "orchestrator run record must show protected approval is forbidden"))
    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_orchestrator_run", validate()))
