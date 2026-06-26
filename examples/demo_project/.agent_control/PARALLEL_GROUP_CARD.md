# PARALLEL_GROUP_CARD

```yaml
parallel_group_card:
  group_id: PG-001
  objective: "Validate read-only worker governance."
  workers:
    - task_id: WT-001
      role: explore
      artifact_root: .agent_control/workers/WT-001/
    - task_id: WT-002
      role: review
      artifact_root: .agent_control/workers/WT-002/
  write_policy:
    default: read_only
    single_writer_required: true
    writer_task_id: ""
  synthesis_required: true
  controller_synthesis_ref: .agent_control/REVIEW_DECISION.md#review_decision
```
