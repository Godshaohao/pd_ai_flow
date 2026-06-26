#!/usr/bin/env python3
from __future__ import annotations

import re
from validator_lib import Finding, finish, has_key, load_control, scalar


def validate() -> list[Finding]:
    findings: list[Finding] = []

    text = load_control("PARALLEL_GROUP_CARD.md", findings)
    if not text:
        return findings
    if "default: read_only" not in text:
        findings.append(Finding("fail", "parallel workers must default to read_only"))
    writer = scalar(text, "writer_task_id")
    writer_values = [x for x in re.findall(r"writer_task_id:\s*([^\\n]+)", text) if x.strip().strip('\"') not in {"", "null"}]
    if len(writer_values) > 1:
        findings.append(Finding("fail", "parallel group has multiple writer_task_id values"))
    if "synthesis_required: true" in text and not scalar(text, "controller_synthesis_ref"):
        findings.append(Finding("fail", "synthesis_required requires controller_synthesis_ref"))

    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_parallel_workers", validate()))
