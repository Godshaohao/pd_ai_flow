---
artifact_id: protocol.dashboard_policy
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# DASHBOARD_POLICY

## 中文摘要

Dashboard 是 attention surface，不是真相源。v2.1 使用一个 `control_panel.html`，内部集成多个板块。

## Required Panels

- Current State
- Next Single Action
- Active Decisions
- Decision Chain
- Exploration Map
- Skill Runs
- Open-source Skill Trust Tier
- Angle Review Summary
- Critical Minority
- Weakest Evidence
- Human Review Queue
- Validator Status
- Worker Board
- MCP Tool Status
- Orchestrator Run

## Rules

- HTML must display source artifact refs.
- HTML must display last rendered time.
- HTML must display freshness status.
- HTML must not hide blocking unknowns.
- HTML must not write back to `.agent_control/`.
- HTML must not replace `REVIEW_DECISION.md`.

## Validator

- `validate_dashboard_freshness.py`
