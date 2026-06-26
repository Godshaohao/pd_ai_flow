#!/usr/bin/env python3
from __future__ import annotations

from validator_lib import CONTROL, Finding, finish, has_key, load_control, scalar


def validate() -> list[Finding]:
    findings: list[Finding] = []

    text = load_control("CONTEXT_INDEX.md", findings)
    if not text:
        return findings
    for key in ["current_goal", "current_phase", "risk_level", "next_single_action", "active_decisions", "evidence_refs"]:
        if not has_key(text, key):
            findings.append(Finding("fail", f"CONTEXT_INDEX.md missing key: {key}"))
    if scalar(text, "current_profile") != "skill-local":
        findings.append(Finding("fail", "current_profile must default to skill-local"))
    if "next_suggested_action" in text:
        findings.append(Finding("fail", "CONTEXT_INDEX.md must not store skill next_suggested_action as official state"))

    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_context_index", validate()))
