<!-- generated-by: adapters/generate_adapters.py -->
<!-- platform: opencode -->
<!-- do-not-edit: generated from AGENTS.md, .agents/skills, .agents/adapters, and platform templates -->

---
artifact_id: agents.bootstrap
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
delete_policy: protected
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# AGENTS.md — Engineering Agent Control Kernel

## Default Mode

Default to `skill-local`. Use one focused skill before escalating to a full workflow.

## Startup Read Order

1. `AGENTS.md`
2. `MANIFEST.md`
3. `.agent_control/CONTEXT_INDEX.md`
4. Active task / gate digest if referenced by `CONTEXT_INDEX.md`
5. Selected `.agents/skills/*/SKILL.md`

Do not read full specs, raw logs, archives, rendered HTML, or full worker outputs by default.

## Control Principle

Engineer / Controller owns the process. Skills perform local actions. Artifacts preserve truth. Validators enforce hard constraints. Orchestrator coordinates but does not approve. Dashboard presents attention, not truth. Human / Owner approves protected risk.

## Non-negotiable Guardrails

- Do not perform destructive actions without explicit approval.
- Do not write outside declared scope without approval.
- Do not expose secrets, credentials, customer data, or hidden config.
- Do not declare PASS / DONE without evidence refs.
- Do not treat rendered HTML as source of truth.
- Do not let skills write official `next_single_action`.
- Do not let orchestrator approve protected actions.
- Unknown MCP servers are disabled by default.
- Parallel workers default to read-only; one writer maximum.
- If blocked, produce a gate result and one next action.

## Runtime Truth

`.agent_control/` is the runtime truth root. `dashboard/rendered/` is only a rendered attention surface.

## Output Policy

Default output is a concise Human Brief in Chinese. Machine records should be written as artifact refs when needed.
