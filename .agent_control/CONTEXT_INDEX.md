# CONTEXT_INDEX

```yaml
context_index:
  current_profile: skill-local
  current_goal: "Run Engineering Agent Control Kernel v2.1 as the default agent workflow."
  current_phase: INIT
  risk_level: R1
  active_skill: load-state
  active_gate: evidence_gate
  next_single_action: "Review v2.1 bootstrap artifacts, then run validators before any governed action."
  must_read:
    - .agent_control/CONTEXT_INDEX.md
    - .agent_control/STATE.md
    - .agent_control/REVIEW_DECISION.md
  may_read_if_needed:
    - .agent_control/DECISION_LOG.md
    - .agent_control/EXPLORATION_MAP.md
    - .agents/skills/load-state/SKILL.md
  do_not_read_by_default:
    - raw logs
    - archive
    - rendered_html
    - dashboard/rendered
    - full worker outputs
  active_decisions:
    - DEC-001
  blocking_unknowns:
    - id: U-001
      question: "Which real project will first adopt v2.1?"
      ref: .agent_control/EXPLORATION_MAP.md#U-001
  evidence_refs:
    - E-001
```
