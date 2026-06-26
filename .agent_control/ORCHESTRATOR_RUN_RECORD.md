# ORCHESTRATOR_RUN_RECORD

```yaml
orchestrator_run_record:
  run_id: ORCH-20260519-110441
  status: completed
  mode: render-dashboard
  started_at: "2026-05-19T11:04:41"
  ended_at: "2026-05-19T11:04:41"
  steps:
    - step_id: STEP-001
      action: "read context index"
      actor: orchestrator
      status: completed
      input_refs:
        - .agent_control/CONTEXT_INDEX.md
      output_refs: []
      side_effects: []
    - step_id: STEP-002
      action: "run validators"
      actor: validator
      status: pass
      input_refs:
        - validators/validate_all.py
      output_refs:
        - .agent_control/VALIDATION_SUMMARY.md
      side_effects:
        - "local validator execution"
    - step_id: STEP-003
      action: "artifact router writes runtime summaries"
      actor: orchestrator
      status: completed
      input_refs:
        - validators/validate_all.py
      output_refs:
        - .agent_control/TRACE_SUMMARY.md
        - .agent_control/ORCHESTRATOR_RUN_RECORD.md
      side_effects:
        - "runtime artifact update"
  validators:
    - validator: validate_all.py
      status: pass
      ref: validators/validate_all.py
  forbidden_actions_checked:
    - "approve protected action"
    - "write product code without declared scope"
    - "call unknown MCP"
    - "HTML writeback to truth source"
  captured_stdout_ref: orchestrator/run_record.yaml#stdout-summary
  next_single_action: "Controller reviews this run record and chooses the next action."
```
