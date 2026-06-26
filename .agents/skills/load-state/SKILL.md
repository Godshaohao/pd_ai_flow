---
name: load-state
description: Use when starting or resuming a session and only a compact runtime digest should be loaded.
---

# load-state / 读状态

## Purpose

读取 `.agent_control/CONTEXT_INDEX.md` 和必要摘要，回答当前目标、风险、下一步和必须人审项。

## Required Output

```yaml
skill_result:
  skill_name: "load-state"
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
