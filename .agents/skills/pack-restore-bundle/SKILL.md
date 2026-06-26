---
name: pack-restore-bundle
description: Use when packing a folder or repository into a portable JSON text bundle, restoring a JSON bundle into files, or giving reproducible pack and restore commands. Uses scripts/text_bundle.py as the deterministic implementation and must report both the pack command and the restore command after packing.
---

# pack-restore-bundle / 打包还原

## Purpose

把目录打包成可复制的 JSON bundle，或从 JSON bundle 安全还原文件。

## Required Output

```yaml
skill_result:
  skill_name: pack-restore-bundle
  status: completed | partial | blocked | failed
  risk_level: R2
  key_delta: []
  evidence_refs: []
  commands:
    pack_command: ""
    restore_command: ""
  side_effects:
    files_written: []
  next_suggested_action: ""
  requires_gate: false
  required_gate: ""
```

## Tool

使用仓库脚本：

```text
python scripts/text_bundle.py
```

优先使用 Codex bundled Python；如果环境中的 `python` 可用，也可以使用 `python`。

## Pack

```text
python scripts/text_bundle.py pack <source_dir> <bundle_json> -f
```

打包完成后必须给出：

- 实际执行的打包命令
- 对应的还原命令
- bundle 路径
- file_count
- archive_files

## Restore

```text
python scripts/text_bundle.py restore <bundle_json> <restore_dir>
```

如果目标目录已有同名文件，需要用户明确允许后才使用 `-f` 覆盖。

## Rules

- 默认不包含 `archive/**`、rendered HTML、raw logs、二进制和已有 bundle。
- 不把 JSON bundle 当作运行时真相源。
- 不直接写正式 `STATE.md` 或 `DECISION_LOG.md`。
- 还原时必须依赖脚本的 safe path 检查，不能手工拼接路径写文件。
- 打包后必须提供可复现的 pack/restore 命令。
