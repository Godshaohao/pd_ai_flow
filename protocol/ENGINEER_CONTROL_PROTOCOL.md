---
artifact_id: protocol.engineer_control_protocol
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# ENGINEER_CONTROL_PROTOCOL

## 中文摘要

工程师 / Controller 拥有流程。Skill 做局部动作，Validator 做硬检查，Orchestrator 做编排但不批准。

## 权力边界

| Actor | Can | Cannot |
|---|---|---|
| Controller | 选择 next_single_action、接受 decision_candidate、升级流程 | 跳过 validator / approval |
| Skill | 产出 skill_result、evidence_refs、next_suggested_action | 写正式 STATE / DECISION_LOG |
| Validator | pass/warning/fail，阻止缺证据闭环 | 修复业务代码、批准风险 |
| Orchestrator | 路由 skill、跑 validator、写 run_record、渲染 dashboard | 覆盖 Controller、批准 protected action |
| Human / Owner | 批准 R4/R5、业务/组织决策 | 被 AI 自动替代 |

## 默认流程

```text
load-state
  -> selected skill
  -> skill_result
  -> validators
  -> gate_result
  -> Controller accepts/rejects
  -> artifact update
  -> dashboard render
```

## 强制规则

- `next_suggested_action` 只能来自 skill。
- `next_single_action` 只能由 Controller / framework 确认。
- 正式决策必须进入 `DECISION_LOG.md`。
- 所有 PASS / DONE 必须有 `evidence_refs`。
- 触发 protected boundary 时必须进入 Human Review。

## Validator

- `validate_context_index.py`
- `validate_review_decision.py`
- `validate_decision_log.py`
- `validate_tool_boundary.py`
