# SKILL_ADAPTERS

```yaml
skill_adapters:
  - internal_skill_name: diagnose-failure
    external_skill_ref: "mattpocock/skills:diagnose"
    source: matt-pocock
    replacement_level: adopt_with_adapter
    trust_tier: vendored-reviewed
    allowed_use:
      - test failure
      - build failure
      - command failure
    forbidden_use:
      - direct patch without approval
      - protected boundary action
      - declaring root cause without evidence
    output_mapping:
      first_bad_evidence: "skill_result.key_delta[]"
      hypotheses: "skill_result.new_unknowns[]"
      next_probe: "skill_result.next_suggested_action"
    required_gates:
      - evidence_gate
    validators:
      - validate_skill_adapter
      - validate_evidence_refs

  - internal_skill_name: write-handoff
    external_skill_ref: "mattpocock/skills:handoff"
    source: matt-pocock
    replacement_level: adopt_with_adapter
    trust_tier: vendored-reviewed
    allowed_use:
      - context handoff
      - session pause
    forbidden_use:
      - copying full evidence
      - writing DECISION_LOG directly
    output_mapping:
      handoff_summary: "handoff_brief.current_goal"
      references: "handoff_brief.artifact_refs[]"
    required_gates:
      - handoff_gate
    validators:
      - validate_skill_adapter

  - internal_skill_name: zoom-out
    external_skill_ref: "mattpocock/skills:zoom-out"
    source: matt-pocock
    replacement_level: adopt_with_adapter
    trust_tier: vendored-reviewed
    allowed_use:
      - module map
      - system context
    forbidden_use:
      - global decision ownership
      - protected boundary action
    output_mapping:
      system_map: "skill_result.key_delta[]"
      risks: "skill_result.new_unknowns[]"
    required_gates:
      - review_gate
    validators:
      - validate_skill_adapter

  - internal_skill_name: split-work
    external_skill_ref: "mattpocock/skills:to-issues"
    source: matt-pocock
    replacement_level: partial_adapter
    trust_tier: vendored-reviewed
    allowed_use:
      - vertical slice planning
      - AFK/HITL classification
    forbidden_use:
      - creating external issues without approval
      - changing next_single_action directly
    output_mapping:
      slices: "skill_result.key_delta[]"
      next_step: "skill_result.next_suggested_action"
    required_gates:
      - review_gate
    validators:
      - validate_skill_adapter

  - internal_skill_name: clarify-task
    external_skill_ref: "mattpocock/skills:grill-with-docs"
    source: matt-pocock
    replacement_level: learn_with_adapter
    trust_tier: vendored-reviewed
    allowed_use:
      - task clarification
      - acceptance criteria
    forbidden_use:
      - scope expansion without controller
    output_mapping:
      questions: "skill_result.new_unknowns[]"
      clarified_goal: "skill_result.key_delta[]"
    required_gates:
      - context_gate
    validators:
      - validate_skill_adapter

  - internal_skill_name: fix-checks
    external_skill_ref: "openai/skills:gh-fix-ci"
    source: openai-curated
    replacement_level: direct_for_github_actions
    trust_tier: vendored-reviewed
    allowed_use:
      - GitHub Actions failure
      - CI log triage
    forbidden_use:
      - pushing changes
      - merging PRs
      - bypassing evidence gate
    output_mapping:
      failed_check: "skill_result.key_delta[]"
      proposed_fix: "skill_result.next_suggested_action"
    required_gates:
      - evidence_gate
      - review_gate
    validators:
      - validate_skill_adapter

  - internal_skill_name: review-change
    external_skill_ref: "openai/skills:gh-address-comments"
    source: openai-curated
    replacement_level: partial_adapter
    trust_tier: vendored-reviewed
    allowed_use:
      - PR review comments
      - requested changes triage
    forbidden_use:
      - resolving comments without review
      - pushing changes without controller approval
    output_mapping:
      findings: "skill_result.key_delta[]"
      risks: "skill_result.new_unknowns[]"
    required_gates:
      - review_gate
    validators:
      - validate_skill_adapter

  - internal_skill_name: review-risk
    external_skill_ref: "openai/skills:security-threat-model"
    source: openai-curated
    replacement_level: direct_with_adapter
    trust_tier: vendored-reviewed
    allowed_use:
      - protected boundary review
      - security risk review
      - MCP risk review
    forbidden_use:
      - approving risk acceptance
      - changing access control
    output_mapping:
      threats: "skill_result.key_delta[]"
      mitigations: "skill_result.next_suggested_action"
    required_gates:
      - risk_gate
      - human_review
    validators:
      - validate_skill_adapter

  - internal_skill_name: review-risk
    external_skill_ref: "openai/skills:security-best-practices"
    source: openai-curated
    replacement_level: supporting_lens
    trust_tier: vendored-reviewed
    allowed_use:
      - security checklist
      - safe defaults
    forbidden_use:
      - declaring production safe without evidence
    output_mapping:
      best_practices: "skill_result.key_delta[]"
    required_gates:
      - risk_gate
    validators:
      - validate_skill_adapter

  - internal_skill_name: review-risk
    external_skill_ref: "openai/skills:security-ownership-map"
    source: openai-curated
    replacement_level: supporting_lens
    trust_tier: vendored-reviewed
    allowed_use:
      - ownership mapping
      - approval routing
    forbidden_use:
      - assigning owner without human confirmation
    output_mapping:
      ownership_map: "skill_result.key_delta[]"
    required_gates:
      - human_review
    validators:
      - validate_skill_adapter
```
