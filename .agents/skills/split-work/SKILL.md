---
name: split-work
description: Use when work is too large and needs vertical slices or AFK/HITL/OWNER_APPROVAL classification.
---

# split-work / 拆任务

## Purpose

把工作拆成可验证切片、依赖和验收。

## Required Output

```yaml
skill_result:
  skill_name: "split-work"
  status: completed | partial | blocked | failed
  risk_level: R0 | R1 | R2 | R3 | R4 | R5
  key_delta: []
  evidence_refs: []
  new_unknowns: []
  resolved_unknowns: []
  proposed_record_updates: []
  next_suggested_action: ""
  requires_gate: false
  required_gate: ""
  full_artifact_ref: ""
```

## Rules

- Skill 只建议，不裁决。
- Skill 不直接写正式 `STATE.md` 或 `DECISION_LOG.md`。
- 事实必须用 `evidence_refs` 引用，不复制大段证据。
- `next_suggested_action` 不是正式 `next_single_action`。
