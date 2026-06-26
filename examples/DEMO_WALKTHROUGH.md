---
artifact_id: examples.demo_walkthrough
artifact_class: presentation
audience: human
source_of_truth: no
edit_policy: manual_review
delete_policy: safe_to_regenerate
owner: controller
lifecycle: stable
runtime_scope: none
version: v2.1
---

# Demo Walkthrough

## 中文摘要

- **这个文件做什么**：演示如何用 v2.1 runtime artifacts 生成中文优先 Dashboard。
- **谁需要读**：第一次使用 Engineering Agent Control Kernel 的人。
- **是否是真相源**：否。真实状态以 `.agent_control/*.md` 为准。

## 1. Demo 输入

Demo runtime truth 位于：

```text
examples/demo_project/.agent_control/
```

根目录也提供一份当前母本自己的 `.agent_control/`，用于验证内核自举状态。

## 2. 生成 Dashboard

```bash
python dashboard/render_dashboard.py
```

输出文件：

```text
dashboard/rendered/control_panel.html
```

## 3. 验证

主入口：

```bash
python validators/validate_all.py
```

Windows wrapper：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/validate_all.ps1
```

Linux / EDA wrapper：

```csh
csh scripts/validate_all.csh
```

## 4. 边界

HTML 只是 attention surface。若 HTML 与 Markdown/YAML artifact 不一致，以 `.agent_control/*.md` 为准。
