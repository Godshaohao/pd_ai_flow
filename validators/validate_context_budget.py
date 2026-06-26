#!/usr/bin/env python3
from __future__ import annotations

from validator_lib import Finding, finish, load_control


def validate() -> list[Finding]:
    findings: list[Finding] = []
    context = load_control("CONTEXT_INDEX.md", findings)
    if not context:
        return findings
    for forbidden in ["archive", "rendered_html", "raw logs", "full worker outputs"]:
        if forbidden not in context:
            findings.append(Finding("fail", f"CONTEXT_INDEX.md must list default forbidden context: {forbidden}"))
    if ".agent_control/CONTEXT_INDEX.md" not in context:
        findings.append(Finding("fail", "CONTEXT_INDEX.md must reference itself as startup digest"))
    if "must_read:" not in context or "may_read_if_needed:" not in context:
        findings.append(Finding("fail", "CONTEXT_INDEX.md must separate must_read and may_read_if_needed"))
    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_context_budget", validate()))
