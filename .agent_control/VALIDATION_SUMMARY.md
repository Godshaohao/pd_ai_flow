# VALIDATION_SUMMARY

```yaml
validation_summary:
  run_id: complete-v2.1-2026-05-29
  status: pass
  validators:
    - name: validate_all.py
      status: pass
      findings: []
    - name: validate_manifest.py
      status: pass
      findings: []
    - name: validate_generated_adapters.py
      status: pass
      findings: []
    - name: link_skill_adapter.py dry-run
      status: pass
      findings:
        - "generated adapter card preview without writing files"
    - name: generated skills_manifest
      status: pass
      findings:
        - "link-skill-adapter appears in generated/codex/skills_manifest.yaml"
        - "link-skill-adapter appears in generated/opencode/skills_manifest.yaml"
        - "pack-restore-bundle appears in generated/codex/skills_manifest.yaml"
        - "pack-restore-bundle appears in generated/opencode/skills_manifest.yaml"
    - name: pack-restore-bundle smoke test
      status: pass
      findings:
        - "packed 168 files into agent_kernel_text_bundle.json"
        - "bundle has archive_files=0"
        - "restore smoke test restored 168 files"
    - name: scripts/validate_all.ps1
      status: pass
      findings: []
    - name: self_test_negative.py
      status: pass
      findings:
        - "missing evidence id failed as expected"
        - "skill suggestion in context failed as expected"
        - "PASS without strong evidence failed as expected"
        - "parallel multi writer failed as expected"
        - "write-capable MCP without approval failed as expected"
        - "missing dashboard panel failed as expected"
        - "stale dashboard failed as expected"
        - "generated adapter drift failed as expected"
    - name: orchestrator route-artifacts
      status: pass
      findings: []
    - name: orchestrator render-dashboard
      status: pass
      findings: []
    - name: orchestrator supervised validate
      status: pass
      findings: []
    - name: validate_all.csh
      status: skipped
      findings:
        - "csh is not installed in this Windows environment"
  blocking_findings: []
  warnings:
    - "csh wrapper exists but was not executed locally because csh is unavailable."
  next_single_action: "Use pack-restore-bundle for portable JSON packaging and include both pack and restore commands after each bundle is created."
```
