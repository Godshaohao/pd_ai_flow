---
name: review-mcp-tool
description: Use when adding, enabling, or changing an MCP server/tool, especially if it has network, auth, write, secret, or destructive capability.
---

# review-mcp-tool / 审 MCP 工具

## Purpose

检查 MCP 的 side_effect_level、auth、data exposure、approval policy、audit log 和 output trust。

## Required Output

```yaml
skill_result:
  skill_name: review-mcp-tool
  status: completed | partial | blocked | failed
  risk_level: R3 | R4 | R5
  key_delta: []
  evidence_refs: []
  mcp_gate:
    decision: allow | ask | deny
    reason_short: ""
  next_suggested_action: ""
  requires_gate: true
  required_gate: mcp_gate
```

## Rules

- Unknown MCP 默认 disabled。
- Write-capable MCP 必须 approval。
- Secret 只能来自 env，不能进入 prompt。
- 不直接写正式 `STATE.md` 或 `DECISION_LOG.md`。
