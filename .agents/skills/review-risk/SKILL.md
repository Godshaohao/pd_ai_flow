---
name: review-risk
description: Use before production, release, deployment, secrets, customer data, access control, external write API, destructive action, irreversible migration, or other protected-boundary work.
---

# review-risk / 审风险

## Purpose

识别 protected boundary、外部副作用、审批需求、rollback 需求和必须人审的问题。

## Required Output

```yaml
skill_result:
  skill_name: review-risk
  status: completed | partial | blocked | failed
  risk_level: R3 | R4 | R5
  key_delta: []
  evidence_refs: []
  new_unknowns: []
  approval_required: true | false
  rollback_required: true | false
  next_suggested_action: ""
  requires_gate: true
  required_gate: risk_gate | human_review
```

## Rules

- 可以建议风险接受材料，不能批准风险接受。
- 不能更改权限、secret、production 或 release 状态。
- 不直接写正式 `STATE.md` 或 `DECISION_LOG.md`。
