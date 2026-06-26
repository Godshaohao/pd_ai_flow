---
artifact_id: protocol.evidence_protocol
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# EVIDENCE_PROTOCOL

## 中文摘要

事实只存一处，其他 artifact 通过 evidence_id/ref 引用。PASS 必须有 strong evidence。

## Evidence Levels

| Level | Meaning |
|---|---|
| confirmed | 有明确证据 |
| inferred | 合理推断 |
| proposed | 建议方案 |
| unknown | 未知 |

## Evidence Record

```yaml
evidence_record:
  evidence_id: E-001
  claim: ""
  evidence_level: confirmed | inferred | proposed | unknown
  strength: strong | medium | weak
  source_ref: ""
  command_ref: ""
  file_ref: ""
  created_by: skill | worker | validator | human | orchestrator
  limitations: []
```

## Rules

- `REVIEW_DECISION.md` 只能引用 evidence，不复制 raw evidence。
- Handoff 只能引用 artifact，不复制完整上下文。
- PASS requires at least one strong evidence.
- BLOCK / NEED_HUMAN requires next_single_action.

## Validator

- `validate_evidence_refs.py`
- `validate_review_decision.py`
