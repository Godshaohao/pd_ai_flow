# WORKER_RESULT_BRIEF

```yaml
worker_result_brief:
  task_id: WT-001
  status: completed
  key_findings:
    - id: C-001
      level: confirmed
      claim: "Parallel workers default to read-only and require controller synthesis."
      evidence_ref: E-001
  blocking_unknowns: []
  side_effects:
    commands_executed: []
    files_written: []
  recommendation:
    next_step: "Keep worker outputs brief in dashboard and store full outputs by reference."
  full_result_ref: .agent_control/workers/WT-001/full_result.md
```
