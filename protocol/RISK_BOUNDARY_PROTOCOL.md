---
artifact_id: protocol.risk_boundary_protocol
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# RISK_BOUNDARY_PROTOCOL

## 中文摘要

风险等级 R0-R5 去领域化。R4/R5 涉及 protected boundary，必须 human approval。

## Risk Model

| Level | Name | Permission | Required Gate |
|---|---|---|---|
| R0 | read_only_context | read/search | context_gate |
| R1 | read_only_analysis | read/search/findings | evidence_gate |
| R2 | proposal_only | proposal/scratch | review_gate |
| R3 | workspace_edit | declared write scope | review_gate + evidence_gate |
| R4 | external_or_release_side_effect | human approval | risk_gate + human_review |
| R5 | destructive_or_protected_boundary | blocked by default | human_review + rollback_plan |

## Protected Boundary

- production
- release
- deployment
- external write API
- secrets / credentials
- customer data
- access control
- infra
- destructive filesystem operation
- irreversible migration

## Gate Rule

- R0-R2 可由 Controller 接受。
- R3 必须声明 write scope、rollback_hint、evidence_refs。
- R4 必须有人审和 rollback plan。
- R5 默认不自动执行，只能生成 review material。

## Validator

- `validate_tool_boundary.py`
- `validate_review_decision.py`
- `validate_mcp_registry.py`
