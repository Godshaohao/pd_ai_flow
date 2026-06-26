---
artifact_id: protocol.context_budget_protocol
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# CONTEXT_BUDGET_PROTOCOL

## 中文摘要

完整闭环在 artifact 和 validator 中闭合；LLM 上下文只承载当前决策所需的最小摘要。

## 默认读取

```yaml
default_read:
  - AGENTS.md
  - .agent_control/CONTEXT_INDEX.md
  - selected_skill/SKILL.md
```

## 默认禁止

```yaml
default_forbidden:
  - full_master_spec
  - full_trace_summary
  - raw_logs
  - old_handoffs
  - archive
  - rendered_html
  - full_worker_outputs
```

## 允许扩展上下文的条件

- validator fail
- evidence conflict
- risk_level >= R4
- human asks why
- current digest insufficient
- review decision requires evidence expansion

## Context Digest 要求

`CONTEXT_INDEX.md` 必须包含：

- current_goal
- current_phase
- current_profile
- risk_level
- next_single_action
- active_decisions
- blocking_unknowns
- evidence_refs

## Validator

- `validate_context_index.py`
- `validate_context_budget.py`
