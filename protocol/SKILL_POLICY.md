---
artifact_id: protocol.skill_policy
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# SKILL_POLICY

## 中文摘要

Skill 是局部能力，不是流程 owner；只能输出 skill_result 和建议。

## Internal Skill Rules

- One skill should do one job.
- Skill frontmatter uses only `name` and `description`.
- Skill outputs `next_suggested_action`, not `next_single_action`.
- Skill may request a gate, but cannot pass a gate.
- Skill cannot write official `STATE.md` or `DECISION_LOG.md` unless explicitly wrapped by Controller.

## External Skill Rules

- Open-source skill cannot be used naked.
- Every external skill needs an adapter card.
- `trust_tier` must be one of:
  - internal
  - vendored-reviewed
  - external-unreviewed
  - blocked

## Adapter Card Required Fields

- internal_skill_name
- external_skill_ref
- trust_tier
- allowed_use
- forbidden_use
- required_gates
- validators

## Validator

- `validate_skill_adapter.py`
- `validate_prompt_injection_risk.py`
