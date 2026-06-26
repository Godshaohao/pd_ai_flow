#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
from validator_lib import ROOT, Finding, finish, load_control, read


def validate() -> list[Finding]:
    findings: list[Finding] = []
    risk = (ROOT / "protocol" / "RISK_BOUNDARY_PROTOCOL.md")
    tool = (ROOT / "protocol" / "TOOL_PERMISSION_PROTOCOL.md")
    if not risk.exists() or not tool.exists():
        findings.append(Finding("fail", "risk/tool permission protocols must exist"))
        return findings
    risk_text = read(risk)
    tool_text = read(tool)
    for level in ["R0", "R1", "R2", "R3", "R4", "R5"]:
        if level not in risk_text:
            findings.append(Finding("fail", f"RISK_BOUNDARY_PROTOCOL missing {level}"))
    for boundary in ["production", "release", "deployment", "external write API", "secrets", "customer data", "access control", "destructive"]:
        if boundary not in risk_text:
            findings.append(Finding("fail", f"RISK_BOUNDARY_PROTOCOL missing protected boundary: {boundary}"))
    for denied in ["rm *", "git push*", "git clean*", "unknown: deny"]:
        if denied not in tool_text:
            findings.append(Finding("fail", f"TOOL_PERMISSION_PROTOCOL missing deny/default rule: {denied}"))
    mcp = load_control("MCP_REGISTRY.md", findings)
    if "side_effect_level: write_possible" in mcp and "approval_required: true" not in mcp:
        findings.append(Finding("fail", "write_possible MCP requires approval"))
    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_tool_boundary", validate()))
