# Engineering Agent Control Kernel v2.1

## 一句话

小动作自由，大边界可控；流程不拥有判断，工程师拥有判断。

## 权力分配

- Engineer / Controller owns the process.
- Skills perform local actions.
- Artifacts preserve truth.
- Validators enforce hard constraints.
- Orchestrator coordinates but does not approve.
- Permissions enforce real tool boundaries.
- Dashboard presents attention, not truth.
- Human / Owner approves protected risk.

## 默认模式

`skill-local` 是默认模式。只有出现证据冲突、重复失败、并行 worker、MCP、dashboard freshness、protected boundary 或 human review 时，才升级到更重流程。
