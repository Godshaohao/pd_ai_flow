---
artifact_id: protocol.parallel_worker_protocol
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# PARALLEL_WORKER_PROTOCOL

## 中文摘要

默认并行只读。同一时间最多一个 writer。Controller 合并 worker_result。

## Rules

- Every worker must have a worker_task.
- Every worker must have an artifact_root.
- Workers can only write their own worker_result unless explicitly assigned writer.
- Workers cannot write global STATE.
- Workers cannot decide root cause globally.
- Controller synthesis is required.

## Required Artifacts

- `.agent_control/PARALLEL_GROUP_CARD.md`
- `.agent_control/WORKER_RESULT_BRIEF.md`
- `templates/worker_task.yaml`
- `templates/worker_result_brief.yaml`
- `templates/worker_result_full.yaml`

## Validator

- `validate_parallel_workers.py`
