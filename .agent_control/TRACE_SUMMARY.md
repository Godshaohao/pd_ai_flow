# TRACE_SUMMARY

```yaml
trace_summary:
  trace_id: T-ORCH
  status: completed
  actor: orchestrator
  summary: "Orchestrator ran validators and routed validation summary."
  evidence_refs:
    - E-001
  commands:
    - "python validators/validate_all.py"
  side_effects:
    files_written:
      - .agent_control/VALIDATION_SUMMARY.md
      - .agent_control/TRACE_SUMMARY.md
  limitations:
    - "Orchestrator did not approve protected actions."
```
