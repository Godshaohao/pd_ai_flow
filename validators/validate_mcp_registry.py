#!/usr/bin/env python3
from __future__ import annotations

import re
from validator_lib import Finding, finish, load_control


def validate() -> list[Finding]:
    findings: list[Finding] = []

    text = load_control("MCP_REGISTRY.md", findings)
    if not text:
        return findings
    if "unknown_mcp_default: disabled" not in text:
        findings.append(Finding("fail", "unknown MCP must default to disabled"))
    blocks = re.split(r"\n\s*-\s+server_id:", text)
    for block in blocks[1:]:
        if ("side_effect_level: write_possible" in block or "side_effect_level: destructive" in block) and "approval_required: true" not in block:
            findings.append(Finding("fail", "write-capable/destructive MCP requires approval_required: true"))
        if "secret_source: prompt" in block:
            findings.append(Finding("fail", "MCP secrets must not enter prompt"))

    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_mcp_registry", validate()))
