# Engineering Agent Control Kernel v2.1

通用工程 Agent 控制内核。它不绑定 PD/CAD 领域，目标是在复杂、高风险、多步骤工程问题中保持：小 skill 快速执行，大边界由 artifact、validator、orchestrator、permission 和 human review 控制。

## 核心策略

- 规则管红线，skill 干具体活。
- `.agent_control/` 保存运行时真相。
- `validators/validate_all.py` 是跨平台主验证入口。
- Dashboard 只负责看得清，不负责当真相。
- Orchestrator 只编排，不批准 protected action。

## 快速使用

```bash
python validators/validate_all.py
python dashboard/render_dashboard.py
```

Windows wrapper:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/validate_all.ps1
```

Linux / EDA wrapper:

```csh
csh scripts/validate_all.csh
```
