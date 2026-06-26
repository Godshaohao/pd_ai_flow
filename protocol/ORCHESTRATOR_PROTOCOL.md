---
artifact_id: protocol.orchestrator_protocol
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# ORCHESTRATOR_PROTOCOL

## 中文摘要

Orchestrator 可运行 validators、写 run record、渲染 dashboard、路由 artifact；不能批准 protected action。

## Stages

| Stage | May Do | Must Not Do |
|---|---|---|
| O0 dry-run | read context, plan steps | write product code |
| O1 validator runner | run validators, summarize | auto-fix |
| O2 artifact router | write allowed runtime artifacts | edit business source |
| O3 dashboard renderer | render HTML from artifacts | HTML writeback |
| O4 supervised executor | run allowlisted local commands | bypass approval |
| O5 MCP gateway | call approved MCP | call unknown MCP |

## Required Records

- `orchestrator/run_manifest.yaml`
- `orchestrator/run_record.yaml`
- `.agent_control/ORCHESTRATOR_RUN_RECORD.md`

## Supervised Mode Rules

- command must be allowlisted
- risk_level must be <= R3 unless human approved
- side_effects must be recorded
- validators must run after execution

## Validator

- `validate_orchestrator_run.py`
- `validate_tool_boundary.py`
