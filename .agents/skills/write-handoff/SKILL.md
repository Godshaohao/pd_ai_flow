---
name: write-handoff
description: Use when pausing, changing sessions, compacting context, or handing work to another agent.
---

# write-handoff / 写交接

## Purpose

生成短 handoff，使用 artifact refs，不复制完整上下文。

## Required Output

```yaml
skill_result:
  skill_name: "write-handoff"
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
