---
artifact_id: manifest.engineering_agent_kernel
artifact_class: protocol
audience: mixed
source_of_truth: yes
edit_policy: manual_review
delete_policy: protected
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# MANIFEST

```yaml
manifest:
  repo_role: Engineering Agent Control Kernel
  version: v2.1
  runtime_truth_root: .agent_control

  protected:
    - AGENTS.md
    - MANIFEST.md
    - ENGINEERING_AGENT_CONTROL_KERNEL_v2.1.md
    - README.md
    - START_HERE.md
    - DOCUMENT_MAP.md
    - ARCHITECTURE_OVERVIEW.md
    - protocol/ENGINEER_CONTROL_PROTOCOL.md
    - protocol/CONTEXT_BUDGET_PROTOCOL.md
    - protocol/RISK_BOUNDARY_PROTOCOL.md
    - protocol/TOOL_PERMISSION_PROTOCOL.md
    - protocol/HOOK_GATE_PROTOCOL.md
    - protocol/EVIDENCE_PROTOCOL.md
    - protocol/ARTIFACT_PROTOCOL.md
    - protocol/SKILL_POLICY.md
    - protocol/ORCHESTRATOR_PROTOCOL.md
    - protocol/PARALLEL_WORKER_PROTOCOL.md
    - protocol/MCP_SECURITY_POLICY.md
    - protocol/DASHBOARD_POLICY.md
    - protocol/ADAPTER_GENERATION_POLICY.md
    - scripts/text_bundle.py
    - adapters/link_skill_adapter.py
    - adapters/generate_adapters.py
    - dashboard/render_dashboard.py

  runtime_artifacts:
    - .agent_control/ANGLE_REVIEW.md
    - .agent_control/CHECKPOINT.md
    - .agent_control/CONTEXT_INDEX.md
    - .agent_control/DECISION_LOG.md
    - .agent_control/EVIDENCE.md
    - .agent_control/EXPLORATION_MAP.md
    - .agent_control/FAILURE_BRIEF.md
    - .agent_control/HANDOFF.md
    - .agent_control/HUMAN_REVIEW_QUEUE.md
    - .agent_control/MCP_AUDIT_LOG.md
    - .agent_control/MCP_REGISTRY.md
    - .agent_control/ORCHESTRATOR_RUN_RECORD.md
    - .agent_control/PARALLEL_GROUP_CARD.md
    - .agent_control/PROGRESS.md
    - .agent_control/REVIEW_DECISION.md
    - .agent_control/SKILL_ADAPTERS.md
    - .agent_control/SKILL_RUN_LOG.md
    - .agent_control/STATE.md
    - .agent_control/TASKS.md
    - .agent_control/TRACE_SUMMARY.md
    - .agent_control/VALIDATION_SUMMARY.md
    - .agent_control/WORKER_RESULT_BRIEF.md

  skills:
    - .agents/skills/check-evidence/SKILL.md
    - .agents/skills/clarify-task/SKILL.md
    - .agents/skills/diagnose-failure/SKILL.md
    - .agents/skills/fix-checks/SKILL.md
    - .agents/skills/load-state/SKILL.md
    - .agents/skills/link-skill-adapter/SKILL.md
    - .agents/skills/make-dashboard/SKILL.md
    - .agents/skills/pack-restore-bundle/SKILL.md
    - .agents/skills/rethink-plan/SKILL.md
    - .agents/skills/review-architecture/SKILL.md
    - .agents/skills/review-change/SKILL.md
    - .agents/skills/review-from-angles/SKILL.md
    - .agents/skills/review-mcp-tool/SKILL.md
    - .agents/skills/review-risk/SKILL.md
    - .agents/skills/review-skill/SKILL.md
    - .agents/skills/save-progress/SKILL.md
    - .agents/skills/split-work/SKILL.md
    - .agents/skills/write-brief/SKILL.md
    - .agents/skills/write-handoff/SKILL.md
    - .agents/skills/zoom-out/SKILL.md

  skill_adapters:
    - .agents/adapters/matt-diagnose.yaml
    - .agents/adapters/matt-handoff.yaml
    - .agents/adapters/matt-to-issues.yaml
    - .agents/adapters/matt-zoom-out.yaml
    - .agents/adapters/openai-gh-address-comments.yaml
    - .agents/adapters/openai-gh-fix-ci.yaml
    - .agents/adapters/openai-security-best-practices.yaml
    - .agents/adapters/openai-security-ownership-map.yaml
    - .agents/adapters/openai-security-threat-model.yaml

  templates:
    - templates/angle_review.yaml
    - templates/checkpoint.yaml
    - templates/context_digest.yaml
    - templates/context_index.yaml
    - templates/dashboard_manifest.yaml
    - templates/decision_log.yaml
    - templates/decision_log_entry.yaml
    - templates/evidence_record.yaml
    - templates/evidence_ref.yaml
    - templates/exploration_map.yaml
    - templates/failure_brief.yaml
    - templates/gate_result.yaml
    - templates/handoff.yaml
    - templates/handoff_brief.yaml
    - templates/hook_result.yaml
    - templates/lens_catalog.yaml
    - templates/mcp_registry.yaml
    - templates/mcp_tool_card.yaml
    - templates/orchestrator_run_manifest.yaml
    - templates/orchestrator_run_record.yaml
    - templates/parallel_group_card.yaml
    - templates/progress_update.yaml
    - templates/rethink_result.yaml
    - templates/review_decision.yaml
    - templates/skill_adapter.yaml
    - templates/skill_result.yaml
    - templates/state_snapshot.yaml
    - templates/task_card.yaml
    - templates/trace_summary.yaml
    - templates/validation_summary.yaml
    - templates/worker_result_brief.yaml
    - templates/worker_result_full.yaml
    - templates/worker_task.yaml
    - templates/work_contract.yaml

  validators:
    - validators/validate_all.py
    - validators/validate_manifest.py
    - validators/validate_context_budget.py
    - validators/validate_context_index.py
    - validators/validate_evidence_refs.py
    - validators/validate_review_decision.py
    - validators/validate_decision_log.py
    - validators/validate_skill_adapter.py
    - validators/validate_angle_review.py
    - validators/validate_parallel_workers.py
    - validators/validate_mcp_registry.py
    - validators/validate_tool_boundary.py
    - validators/validate_orchestrator_run.py
    - validators/validate_generated_adapters.py
    - validators/validate_dashboard_freshness.py
    - validators/self_test_negative.py
    - validators/validator_lib.py

  orchestrator:
    - orchestrator/README.md
    - orchestrator/agent_loop.py
    - orchestrator/run_manifest.yaml
    - orchestrator/run_record.yaml

  adapters:
    - adapters/link_skill_adapter.py
    - adapters/generate_adapters.py
    - adapters/codex/AGENTS.template.md
    - adapters/codex/config.template.toml
    - adapters/codex/skills_manifest.template.yaml
    - adapters/opencode/AGENTS.template.md
    - adapters/opencode/opencode.template.json
    - adapters/opencode/skills_manifest.template.yaml

  generated_outputs:
    - generated/codex/AGENTS.md
    - generated/codex/.codex/config.toml
    - generated/codex/skills_manifest.yaml
    - generated/opencode/AGENTS.md
    - generated/opencode/opencode.json
    - generated/opencode/skills_manifest.yaml

  safe_to_regenerate:
    - dashboard/rendered/
    - generated/

  archive_only:
    - archive/
```
