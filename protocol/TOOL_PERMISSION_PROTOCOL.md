---
artifact_id: protocol.tool_permission_protocol
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# TOOL_PERMISSION_PROTOCOL

## 中文摘要

Prompt 规则不够。危险动作必须由 sandbox、approval、validator 和 tool permission 共同约束。

## Permission Baseline

```yaml
read:
  default: allow
  deny:
    - "*.env"
    - "*.env.*"
edit:
  default: ask
  protected:
    - .agent_control/DECISION_LOG.md
    - .agent_control/REVIEW_DECISION.md
    - generated/**
bash:
  default: ask
  deny:
    - rm *
    - git push*
    - git clean*
    - destructive filesystem operations
external_directory:
  default: ask
mcp:
  unknown: deny
  write_possible: ask
```

## Tool Boundary Rule

- R3 写入必须声明 write scope。
- R4/R5 不能靠 prompt 自律，必须 approval。
- Orchestrator supervised mode 只能执行 allowlisted local commands。
- MCP write tools 需要 registry + audit + approval。

## Validator

- `validate_tool_boundary.py`
- `validate_mcp_registry.py`
- `validate_orchestrator_run.py`
