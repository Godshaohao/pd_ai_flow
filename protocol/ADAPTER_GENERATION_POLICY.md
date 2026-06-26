---
artifact_id: protocol.adapter_generation_policy
artifact_class: protocol
audience: agent
source_of_truth: yes
edit_policy: manual_review
owner: controller
lifecycle: stable
runtime_scope: global
version: v2.1
---

# ADAPTER_GENERATION_POLICY

## 中文摘要

Codex / OpenCode adapter 从 canonical source 生成。Generated outputs 不应手工维护。

## Canonical Sources

- AGENTS.md
- protocol/*.md
- templates/*.yaml
- .agents/skills/*/SKILL.md
- .agents/adapters/*.yaml
- adapters/*/*.template.*

## Generated Outputs

- generated/codex/AGENTS.md
- generated/codex/.codex/config.toml
- generated/codex/skills_manifest.yaml
- generated/opencode/AGENTS.md
- generated/opencode/opencode.json
- generated/opencode/skills_manifest.yaml

## Rules

- Generated files must declare their source.
- Manual edits to generated files are discouraged.
- OpenCode defaults to ask/deny for dangerous operations.
- Codex baseline uses workspace-write with approval boundary.

## Validator

- `validate_tool_boundary.py`
- `validate_skill_adapter.py`
