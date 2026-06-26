# EVIDENCE

```yaml
evidence_records:
  - evidence_id: E-001
    claim: "The v2.1 kernel has a declared runtime truth root and validator entrypoint."
    evidence_level: confirmed
    strength: strong
    source_ref: AGENTS.md
    command_ref: "python validators/validate_all.py"
    file_ref: validators/validate_all.py
    created_by: controller
    created_at: "2026-05-19T00:00:00+08:00"
    limitations:
      - "This validates the kernel scaffold, not a downstream project."
```
