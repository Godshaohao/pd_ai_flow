---
name: fix-checks
description: Use when CI, tests, lint, build, type check, format check, pre-commit, or GitHub Actions fail. Finds first bad evidence and proposes the smallest safe next action; does not push or merge.
---

# fix-checks / 修自动检查

## Purpose

找到哪个自动检查失败、抽取关键错误、判断 failure class，并提出最小修复建议。

## Required Output

```yaml
skill_result:
  skill_name: fix-checks
  status: completed | partial | blocked | failed
  risk_level: R1 | R2 | R3
  failed_check: ""
  failure_class: test | lint | build | typecheck | dependency | environment | unknown
  first_bad_evidence: ""
  evidence_refs: []
  proposed_fix: ""
  next_suggested_action: ""
  requires_gate: true
  required_gate: evidence_gate
```

## Rules

- 不直接 push、merge、发布或修改外部系统。
- 不把退出码单独当作 PASS 证据。
- 不直接写正式 `STATE.md` 或 `DECISION_LOG.md`。
