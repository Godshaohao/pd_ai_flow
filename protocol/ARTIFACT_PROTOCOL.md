---
artifact_id: protocol.artifact_protocol
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# ARTIFACT_PROTOCOL

## 中文摘要

`.agent_control/` 是运行时真相源。Dashboard、brief、generated adapters 都不是事实源。

## Runtime Artifact Classes

| Artifact | Update Rule | Purpose |
|---|---|---|
| CONTEXT_INDEX.md | overwrite current digest | startup and resume |
| STATE.md | overwrite current state | runtime state |
| PROGRESS.md | overwrite current progress | round summary |
| DECISION_LOG.md | append-only | formal decisions |
| EXPLORATION_MAP.md | update with retained history | paths and unknowns |
| EVIDENCE.md | append evidence records | claim support |
| REVIEW_DECISION.md | overwrite latest review | pass/fix/block |
| HANDOFF.md | overwrite compact handoff | context transfer |
| VALIDATION_SUMMARY.md | overwrite latest validation | validator status |

## Rules

- A fact has one owner artifact.
- Generated HTML must include source refs.
- `DECISION_LOG.md` is append-only.
- `PROGRESS.md` may propose decision_candidates but cannot silently accept them.

## Validator

- `validate_decision_log.py`
- `validate_evidence_refs.py`
- `validate_dashboard_freshness.py`
