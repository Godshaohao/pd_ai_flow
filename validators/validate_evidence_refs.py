#!/usr/bin/env python3
from __future__ import annotations

import re
from validator_lib import CONTROL, Finding, finish, ids, load_control, read


def validate() -> list[Finding]:
    findings: list[Finding] = []

    evidence = load_control("EVIDENCE.md", findings)
    if not evidence:
        return findings
    evidence_ids = set(ids(evidence, "evidence_id"))
    if not evidence_ids:
        findings.append(Finding("fail", "EVIDENCE.md has no evidence_id"))
    for name in ["REVIEW_DECISION.md", "DECISION_LOG.md", "CONTEXT_INDEX.md", "HANDOFF.md"]:
        text = load_control(name, findings)
        for ref in re.findall(r"E-[0-9][A-Za-z0-9_-]*", text):
            if ref not in evidence_ids:
                findings.append(Finding("fail", f"{name} references missing evidence id: {ref}"))
    if evidence.count("raw_evidence:") > 0:
        findings.append(Finding("warning", "Evidence records should reference raw evidence instead of copying it"))

    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_evidence_refs", validate()))
