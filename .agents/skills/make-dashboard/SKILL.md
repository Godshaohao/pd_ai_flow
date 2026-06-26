---
name: make-dashboard
description: Use when rendering or reviewing dashboard HTML from .agent_control artifacts. Writes rendered HTML only and never treats HTML as truth source.
---

# make-dashboard / 做看板

## Purpose

从 `.agent_control/` artifact 渲染 Dashboard，并记录 source refs、freshness、blocking unknowns 和 human review 状态。

## Required Output

```yaml
skill_result:
  skill_name: make-dashboard
  status: completed | partial | blocked | failed
  risk_level: R2
  key_delta:
    - dashboard/rendered/control_panel.html
  evidence_refs: []
  side_effects:
    files_written:
      - dashboard/rendered/control_panel.html
  next_suggested_action: ""
  requires_gate: true
  required_gate: dashboard_check
```

## Rules

- 只写 rendered HTML。
- 不允许 HTML 写回 truth source。
- 不隐藏 blocking unknowns。
- 不直接写正式 `STATE.md` 或 `DECISION_LOG.md`。
