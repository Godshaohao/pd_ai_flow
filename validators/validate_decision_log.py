#!/usr/bin/env python3
from __future__ import annotations

import re
from validator_lib import Finding, finish, ids, load_control


def validate() -> list[Finding]:
    findings: list[Finding] = []

    text = load_control("DECISION_LOG.md", findings)
    if not text:
        return findings
    decision_ids = ids(text, "decision_id")
    if not decision_ids:
        findings.append(Finding("fail", "DECISION_LOG.md has no decision_id"))
    if len(decision_ids) != len(set(decision_ids)):
        findings.append(Finding("fail", "DECISION_LOG.md has duplicate decision_id"))
    for required in ["decided_by:", "reason_short:", "evidence_refs:", "related_next_action:"]:
        if required not in text:
            findings.append(Finding("fail", f"DECISION_LOG.md missing {required}"))
    for supersedes in re.findall(r"supersedes:\s*([A-Za-z0-9_-]+)", text):
        if supersedes not in decision_ids and supersedes.lower() != "null":
            findings.append(Finding("fail", f"supersedes references missing decision: {supersedes}"))

    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_decision_log", validate()))
