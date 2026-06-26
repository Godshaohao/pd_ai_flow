# MCP_REGISTRY

```yaml
mcp_registry:
  unknown_mcp_default: disabled
  servers:
    - server_id: docs-local
      type: local
      status: approved
      purpose: "Read-only documentation lookup"
      owner: controller
      auth:
        method: none
        secret_source: env_only
      allowed_agents:
        - controller
      allowed_tools:
        - search
      denied_tools:
        - write
        - delete
      side_effect_level: read_only
      approval_required: false
      audit_log: .agent_control/MCP_AUDIT_LOG.md
    - server_id: external-writer-example
      type: remote
      status: disabled
      purpose: "Example write-capable MCP that stays disabled until approved"
      owner: controller
      auth:
        method: env_token
        secret_source: env_only
      allowed_agents: []
      allowed_tools: []
      denied_tools:
        - "*"
      side_effect_level: write_possible
      approval_required: true
      audit_log: .agent_control/MCP_AUDIT_LOG.md
```
