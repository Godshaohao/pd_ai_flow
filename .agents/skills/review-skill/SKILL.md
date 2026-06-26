---
name: review-skill
description: Use before installing, vendoring, editing, trusting, or enabling an internal or open-source skill.
---

# review-skill / 审 Skill

## Purpose

审查 skill 来源、description、权限、输出、adapter card、trust tier、prompt injection 风险和 required gates。

## Required Output

```yaml
skill_result:
  skill_name: review-skill
  status: completed | partial | blocked | failed
  risk_level: R1 | R2 | R3 | R4
  key_delta: []
  evidence_refs: []
  trust_tier: internal | vendored-reviewed | external-unreviewed | blocked
  next_suggested_action: ""
  requires_gate: true
  required_gate: skill_adapter_gate
```

## Rules

- 开源 skill 不能裸接入。
- External-unreviewed 默认只读，不能跑脚本、写文件或访问 secret。
- 不直接写正式 `STATE.md` 或 `DECISION_LOG.md`。
