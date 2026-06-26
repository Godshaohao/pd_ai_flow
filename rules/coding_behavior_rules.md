# Coding Behavior Rules

文档状态: `Ready`

用途: 作为 Engineering Agent Control Kernel 的常驻编码行为约束。它不是业务 skill。

## 1. 改动前

- 先明确目标、范围、验收标准和禁止区域。
- 不假设工具版本、路径权限、运行模式、外部系统状态或报告含义。
- 先冻结输入、输出、副作用和 rollback，再写 patch。
- 触碰 protected boundary 前必须确认是否进入 `governed`。

## 2. 改动中

- 只做与目标直接相关的最小改动。
- 不做顺手重构、格式化大扫除或隐藏行为变化。
- 生成文件路径应 deterministic，重复运行应 idempotent。
- 不未经批准写 production、release、deployment、customer data、secrets、access control 或 external write API。

## 3. 完成前

- 没有 evidence 不宣称完成。
- 命令退出码不能单独作为 pass 证据。
- Patch 必须记录影响范围、执行命令、输出路径、side effects 和 rollback。
- 高风险结论必须保留 owner review。
