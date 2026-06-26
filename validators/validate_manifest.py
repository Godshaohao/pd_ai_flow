#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path

from validator_lib import ROOT, Finding, finish, read


def list_section(text: str, name: str) -> list[str]:
    match = re.search(rf"(?ms)^\s*{re.escape(name)}:\s*\n(.*?)(?=^\s*[A-Za-z_][A-Za-z0-9_-]*:\s*|\Z)", text)
    if not match:
        return []
    return [m.group(1).strip() for m in re.finditer(r"(?m)^\s*-\s+(.+?)\s*$", match.group(1))]


def validate() -> list[Finding]:
    findings: list[Finding] = []
    manifest = ROOT / "MANIFEST.md"
    if not manifest.exists():
        return [Finding("fail", "missing MANIFEST.md")]
    text = read(manifest)
    required_sections = [
        "protected",
        "runtime_artifacts",
        "skill_adapters",
        "templates",
        "validators",
        "orchestrator",
        "adapters",
        "generated_outputs",
        "safe_to_regenerate",
    ]
    all_entries: list[str] = []
    for section in required_sections:
        entries = list_section(text, section)
        if not entries:
            findings.append(Finding("fail", f"MANIFEST.md missing or empty section: {section}"))
        all_entries.extend(entries)
    for rel in all_entries:
        if rel.endswith("/"):
            if not (ROOT / rel).exists():
                findings.append(Finding("fail", f"manifest directory missing: {rel}"))
        elif not (ROOT / rel).exists():
            findings.append(Finding("fail", f"manifest file missing: {rel}"))
    generated = list_section(text, "generated_outputs")
    for rel in generated:
        if "generated/" not in rel:
            findings.append(Finding("fail", f"generated_outputs entry must be under generated/: {rel}"))
    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_manifest", validate()))
