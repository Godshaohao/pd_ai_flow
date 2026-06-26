#!/usr/bin/env python3
from __future__ import annotations

from validator_lib import ROOT, CONTROL, Finding, finish, read


def validate() -> list[Finding]:
    findings: list[Finding] = []

    dashboard = ROOT / "dashboard" / "rendered" / "control_panel.html"
    if not dashboard.exists():
        findings.append(Finding("fail", "dashboard/rendered/control_panel.html missing"))
        return findings
    html_text = read(dashboard)
    if "HTML 不是事实源" not in html_text:
        findings.append(Finding("fail", "dashboard must state that HTML is not truth source"))
    required_panels = [
        "Current State",
        "Next Single Action",
        "Active Decisions",
        "Decision Chain",
        "Exploration Map",
        "Skill Runs",
        "Open-source Skill Trust Tier",
        "Angle Review Summary",
        "Critical Minority",
        "Weakest Evidence",
        "Human Review Queue",
        "Validator Status",
        "Worker Board",
        "MCP Tool Status",
        "Orchestrator Run",
    ]
    for panel in required_panels:
        if panel not in html_text:
            findings.append(Finding("fail", f"dashboard missing required panel: {panel}"))
    source_files = [
        CONTROL / "CONTEXT_INDEX.md",
        CONTROL / "STATE.md",
        CONTROL / "PROGRESS.md",
        CONTROL / "DECISION_LOG.md",
        CONTROL / "EXPLORATION_MAP.md",
        CONTROL / "REVIEW_DECISION.md",
        CONTROL / "VALIDATION_SUMMARY.md",
        CONTROL / "HUMAN_REVIEW_QUEUE.md",
        CONTROL / "SKILL_RUN_LOG.md",
        CONTROL / "SKILL_ADAPTERS.md",
        CONTROL / "ANGLE_REVIEW.md",
        CONTROL / "MCP_REGISTRY.md",
        CONTROL / "MCP_AUDIT_LOG.md",
        CONTROL / "PARALLEL_GROUP_CARD.md",
        CONTROL / "WORKER_RESULT_BRIEF.md",
        CONTROL / "ORCHESTRATOR_RUN_RECORD.md",
    ]
    newest_source = max(p.stat().st_mtime for p in source_files if p.exists())
    if dashboard.stat().st_mtime < newest_source:
        findings.append(Finding("fail", "dashboard is older than source artifacts"))

    return findings


if __name__ == "__main__":
    raise SystemExit(finish("validate_dashboard_freshness", validate()))
