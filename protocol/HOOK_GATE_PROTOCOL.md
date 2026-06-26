---
artifact_id: protocol.hook_gate_protocol
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# HOOK_GATE_PROTOCOL

## 中文摘要

Hook 是守门信号，Gate 是推进裁决。两者都不能拥有全局决策权。

## Hook Result

```yaml
hook_result:
  hook_id: risk_check | evidence_check | review_check | context_check | permission_check | mcp_check | dashboard_check
  status: pass | warning | block
  reason_short: ""
  triggered_rules: []
  artifact_refs: []
  next_required_decision: ""
```

## Gate Result

```yaml
gate_result:
  gate_id: risk_gate | evidence_gate | review_gate | handoff_gate | mcp_gate | orchestrator_gate | parallel_gate
  decision: allow | fix | block | need_human
  reason_short: ""
  accepted_evidence: []
  blocking_unknowns: []
  required_approval: []
  next_single_action: ""
```

## Trigger Matrix

| Trigger | Gate |
|---|---|
| evidence_refs missing | evidence_gate |
| risk_level >= R3 | review_gate |
| protected boundary | risk_gate + human_review |
| MCP write_possible | mcp_gate |
| parallel writer exists | parallel_gate |
| dashboard stale | dashboard_check |
| repeated failure >= 2 | rethink/review_gate |

## Validator

- `validate_review_decision.py`
- `validate_angle_review.py`
- `validate_parallel_workers.py`
