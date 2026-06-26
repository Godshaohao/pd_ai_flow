#!/usr/bin/env python3
from __future__ import annotations

from validator_lib import Finding, finish, has_key, load_control


def validate() -> list[Finding]:
    findings: list[Finding] = []

    text = load_control("ANGLE_REVIEW.md", findings)
    if not text:
        return findings
    for key in ["angles", "strongest_blocker", "weakest_evidence", "critical_minority", "next_suggested_action", "required_gate"]:
        if not has_key(text, key):
            findings.append(Finding("fail", f"ANGLE_REVIEW.md missing {key}"))
    for lens in ["goal", "evidence", "risk", "validation", "context"]:
        if f"angle: {lens}" not in text:
            findings.append(Finding("fail", f"ANGLE_REVIEW.md missing required lens: {lens}"))
    if "next_single_action:" in text:
        findings.append(Finding("fail", "ANGLE_REVIEW.md must not write official next_single_action"))

    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_angle_review", validate()))
