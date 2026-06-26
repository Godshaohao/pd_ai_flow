#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path
from validator_lib import ROOT, Finding, finish, load_control, read


def adapter_scalar(text: str, key: str) -> str:
    match = re.search(rf"(?m)^\s*{re.escape(key)}:\s*(.*)$", text)
    if not match:
        return ""
    return match.group(1).strip().strip('"').strip("'")


def validate() -> list[Finding]:
    findings: list[Finding] = []

    skills_root = ROOT / ".agents" / "skills"
    if not skills_root.exists():
        findings.append(Finding("fail", ".agents/skills directory missing"))
        return findings
    skill_dirs = [p for p in skills_root.iterdir() if p.is_dir()]
    if len(skill_dirs) < 12:
        findings.append(Finding("fail", "expected at least 12 skills"))
    for skill_dir in skill_dirs:
        skill = skill_dir / "SKILL.md"
        if not skill.exists():
            findings.append(Finding("fail", f"{skill_dir.name} missing SKILL.md"))
            continue
        text = read(skill)
        if not text.startswith("---") or "description:" not in text:
            findings.append(Finding("fail", f"{skill_dir.name} missing skill frontmatter"))
        if "next_suggested_action" not in text:
            findings.append(Finding("fail", f"{skill_dir.name} must output next_suggested_action"))
        if re.search(r"directly write.*DECISION_LOG|直接写正式 `STATE", text, re.I) is None:
            findings.append(Finding("warning", f"{skill_dir.name} should state global-write boundary"))
        adapter = skill_dir / "skill_adapter.yaml"
        if adapter.exists():
            adapter_text = read(adapter)
            for key in ["trust_tier:", "allowed_use:", "forbidden_use:", "required_gates:"]:
                if key not in adapter_text:
                    findings.append(Finding("fail", f"{skill_dir.name}/skill_adapter.yaml missing {key}"))
    adapters_root = ROOT / ".agents" / "adapters"
    if not adapters_root.exists():
        findings.append(Finding("fail", ".agents/adapters directory missing"))
    else:
        adapter_files = sorted(adapters_root.glob("*.yaml"))
        if len(adapter_files) < 8:
            findings.append(Finding("fail", "expected at least 8 external skill adapter cards"))
        for adapter in adapter_files:
            adapter_text = read(adapter)
            for key in ["internal_skill_name:", "external_skill_ref:", "source:", "replacement_level:", "trust_tier:", "allowed_use:", "forbidden_use:", "required_gates:", "validators:"]:
                if key not in adapter_text:
                    findings.append(Finding("fail", f"{adapter.relative_to(ROOT).as_posix()} missing {key}"))
            internal_skill = adapter_scalar(adapter_text, "internal_skill_name")
            external_ref = adapter_scalar(adapter_text, "external_skill_ref")
            if internal_skill and not (skills_root / internal_skill / "SKILL.md").exists():
                findings.append(Finding("fail", f"{adapter.relative_to(ROOT).as_posix()} references missing internal skill: {internal_skill}"))
            if not external_ref:
                findings.append(Finding("fail", f"{adapter.relative_to(ROOT).as_posix()} missing external_skill_ref value"))
            if "external-unreviewed" in adapter_text and "forbidden_use:" not in adapter_text:
                findings.append(Finding("fail", f"{adapter.relative_to(ROOT).as_posix()} external-unreviewed must declare forbidden_use"))
    adapter_log = load_control("SKILL_ADAPTERS.md", findings)
    if adapters_root.exists():
        for adapter in sorted(adapters_root.glob("*.yaml")):
            external_ref = adapter_scalar(read(adapter), "external_skill_ref")
            if external_ref and external_ref not in adapter_log:
                findings.append(Finding("fail", f"SKILL_ADAPTERS.md missing adapter card ref: {external_ref}"))
    for expected in ["mattpocock/skills:diagnose", "mattpocock/skills:handoff", "openai/skills:gh-fix-ci", "openai/skills:security-threat-model"]:
        if expected not in adapter_log:
            findings.append(Finding("fail", f"SKILL_ADAPTERS.md missing adapter mapping: {expected}"))

    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_skill_adapter", validate()))
