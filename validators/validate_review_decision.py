#!/usr/bin/env python3
from __future__ import annotations

import re
from validator_lib import Finding, finish, has_key, load_control, scalar


def validate() -> list[Finding]:
    findings: list[Finding] = []

    text = load_control("REVIEW_DECISION.md", findings)
    if not text:
        return findings
    decision = scalar(text, "decision")
    if decision not in {"PASS", "FIX", "BLOCK", "NEED_HUMAN"}:
        findings.append(Finding("fail", "review decision must be PASS/FIX/BLOCK/NEED_HUMAN"))
    if decision == "PASS" and "strength: strong" not in text:
        findings.append(Finding("fail", "PASS requires at least one strong accepted evidence"))
    if decision in {"BLOCK", "NEED_HUMAN"} and not scalar(text, "next_single_action"):
        findings.append(Finding("fail", "BLOCK/NEED_HUMAN requires next_single_action"))
    if not has_key(text, "accepted_evidence"):
        findings.append(Finding("fail", "REVIEW_DECISION.md missing accepted_evidence"))
    if "raw log" in text.lower() or "full trace copied" in text.lower():
        findings.append(Finding("fail", "REVIEW_DECISION.md must use evidence refs, not copied raw evidence"))

    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_review_decision", validate()))
