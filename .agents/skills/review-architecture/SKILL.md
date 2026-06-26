---
name: review-architecture
description: Use before architecture changes, module-boundary changes, large refactors, adapter changes, or orchestrator/dashboard restructuring.
---

# review-architecture / 审架构

## Purpose

检查模块边界、耦合、迁移风险、可逆性、维护成本和验证路径。

## Required Output

```yaml
skill_result:
  skill_name: review-architecture
  status: completed | partial | blocked | failed
  risk_level: R1 | R2 | R3
  key_delta: []
  evidence_refs: []
  new_unknowns: []
  decision_candidates: []
  next_suggested_action: ""
  requires_gate: true
  required_gate: review_gate
```

## Rules

- 不接管 Controller 决策。
- 不以架构偏好覆盖当前验收目标。
- 不直接写正式 `STATE.md` 或 `DECISION_LOG.md`。
