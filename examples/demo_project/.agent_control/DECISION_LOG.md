# DECISION_LOG

```yaml
decision_log:
  entries:
    - decision_id: DEC-001
      timestamp: "2026-05-19T00:00:00+08:00"
      status: active
      decision_type: migration
      decision: "Switch from PD-specific v2.0 control plane to general Engineering Agent Control Kernel v2.1."
      reason_short: "The workflow should be reusable across complex engineering projects and controlled by validators."
      decided_by: controller
      evidence_refs:
        - E-001
      rejected_options:
        - option: "Keep the legacy runtime root as the main runtime root"
          reason: "The chosen migration mode is direct switch."
      risk_level: R1
      reversible: true
      rollback_hint: "Restore archived v2.0 files from archive/v2.0-pd if needed."
      related_next_action: "Validate the v2.1 kernel scaffold."
      supersedes: null
```
