---
name: zoom-out
description: Use when local work needs system context, module boundaries, callers, or ownership mapping.
---

# zoom-out / 看全局

## Purpose

输出模块地图、接口边界、风险和推荐下钻点。

## Required Output

```yaml
skill_result:
  skill_name: "zoom-out"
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
