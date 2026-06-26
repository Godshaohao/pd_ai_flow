---
name: link-skill-adapter
description: Use after installing, vendoring, or enabling an external or open-source skill that must be connected to the Engineering Agent Control Kernel through .agents/adapters, generated skills manifests, and adapter validators. This skill creates or updates the adapter mapping, refreshes generated Codex/OpenCode skill manifests, and verifies that the skill is not used naked.
---

# link-skill-adapter / 接入 Skill Adapter

## Purpose

把外部或开源 skill 接入 v2.1 架构系统：生成 `.agents/adapters/*.yaml`，刷新 `generated/*/skills_manifest.yaml`，并运行 adapter 校验。

## Required Output

```yaml
skill_result:
  skill_name: link-skill-adapter
  status: completed | partial | blocked | failed
  risk_level: R2 | R3
  key_delta: []
  evidence_refs: []
  side_effects:
    files_written: []
    generated_outputs: []
  next_suggested_action: ""
  requires_gate: true
  required_gate: skill_adapter_gate
```

## Workflow

1. 确认内部承接 skill 已存在于 `.agents/skills/<name>/SKILL.md`。
2. 为外部 skill 创建或更新 `.agents/adapters/<adapter>.yaml`。
3. 运行 `python adapters/generate_adapters.py`，刷新 Codex / OpenCode generated manifest。
4. 运行 `python validators/validate_skill_adapter.py` 和 `python validators/validate_generated_adapters.py`。
5. 完整变更后运行 `python validators/validate_all.py`。
6. 如 `.agent_control/VALIDATION_SUMMARY.md` 更新，重新渲染 Dashboard。

## Preferred Tool

优先使用：

```text
python adapters/link_skill_adapter.py
```

该脚本只写 adapter card、`.agent_control/SKILL_ADAPTERS.md` 和 generated adapter 输出，不批准任何正式决策。

## Rules

- 开源 skill 不能裸接入，必须有 adapter card。
- Adapter 必须声明 `internal_skill_name`、`external_skill_ref`、`source`、`trust_tier`、`allowed_use`、`forbidden_use`、`required_gates`、`validators`。
- `external-unreviewed` 默认只读，不能跑脚本、写文件、读取 secret 或执行 protected action。
- Generated manifest 只能由 `adapters/generate_adapters.py` 生成，不能手改。
- 本 skill 不直接写正式 `STATE.md` 或 `DECISION_LOG.md`。
