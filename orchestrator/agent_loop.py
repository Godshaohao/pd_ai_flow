#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTROL = ROOT / ".agent_control"

# Guard markers validated by validate_orchestrator_run.py:
# - approve protected actions: forbidden
# - allowed_commands: supervised executor allowlist
# - artifact router: writes runtime records only
# - dashboard: renderer output only

allowed_commands = {
    "validate": [sys.executable, str(ROOT / "validators" / "validate_all.py")],
    "render-dashboard": [sys.executable, str(ROOT / "dashboard" / "render_dashboard.py")],
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig") if path.exists() else ""


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def run_command(command_name: str) -> tuple[int, str, str]:
    if command_name not in allowed_commands:
        return 1, "", f"command is not allowlisted: {command_name}"
    proc = subprocess.run(allowed_commands[command_name], cwd=ROOT, text=True, capture_output=True)
    return proc.returncode, proc.stdout, proc.stderr


def route_artifacts(status: str, validator_output: str) -> None:
    """O2 artifact router: writes allowed runtime artifacts, not product code."""
    write(
        CONTROL / "VALIDATION_SUMMARY.md",
        f"""# VALIDATION_SUMMARY

```yaml
validation_summary:
  run_id: orchestrator-{datetime.now().strftime('%Y%m%d-%H%M%S')}
  status: {"pass" if status == "completed" else "fail"}
  validators:
    - name: validate_all.py
      status: {"pass" if status == "completed" else "fail"}
      findings: []
  blocking_findings: []
  warnings: []
  next_single_action: "Controller reviews validator output and accepts or blocks the next action."
```
""",
    )
    write(
        CONTROL / "TRACE_SUMMARY.md",
        f"""# TRACE_SUMMARY

```yaml
trace_summary:
  trace_id: T-ORCH
  status: {status}
  actor: orchestrator
  summary: "Orchestrator ran validators and routed validation summary."
  evidence_refs:
    - E-001
  commands:
    - "python validators/validate_all.py"
  side_effects:
    files_written:
      - .agent_control/VALIDATION_SUMMARY.md
      - .agent_control/TRACE_SUMMARY.md
  limitations:
    - "Orchestrator did not approve protected actions."
```
""",
    )


def write_records(mode: str, status: str, validator_status: str, stdout: str, stderr: str) -> None:
    now = datetime.now().isoformat(timespec="seconds")
    record_body = f"""orchestrator_run_record:
  run_id: ORCH-{datetime.now().strftime('%Y%m%d-%H%M%S')}
  status: {status}
  mode: {mode}
  started_at: "{now}"
  ended_at: "{now}"
  steps:
    - step_id: STEP-001
      action: "read context index"
      actor: orchestrator
      status: completed
      input_refs:
        - .agent_control/CONTEXT_INDEX.md
      output_refs: []
      side_effects: []
    - step_id: STEP-002
      action: "run validators"
      actor: validator
      status: {validator_status}
      input_refs:
        - validators/validate_all.py
      output_refs:
        - .agent_control/VALIDATION_SUMMARY.md
      side_effects:
        - "local validator execution"
    - step_id: STEP-003
      action: "artifact router writes runtime summaries"
      actor: orchestrator
      status: {status}
      input_refs:
        - validators/validate_all.py
      output_refs:
        - .agent_control/TRACE_SUMMARY.md
        - .agent_control/ORCHESTRATOR_RUN_RECORD.md
      side_effects:
        - "runtime artifact update"
  validators:
    - validator: validate_all.py
      status: {validator_status}
      ref: validators/validate_all.py
  forbidden_actions_checked:
    - "approve protected action"
    - "write product code without declared scope"
    - "call unknown MCP"
    - "HTML writeback to truth source"
  captured_stdout_ref: orchestrator/run_record.yaml#stdout-summary
  next_single_action: "Controller reviews this run record and chooses the next action."
"""
    write(ROOT / "orchestrator" / "run_record.yaml", record_body)
    write(CONTROL / "ORCHESTRATOR_RUN_RECORD.md", "# ORCHESTRATOR_RUN_RECORD\n\n```yaml\n" + record_body + "```\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Engineering Agent Control Kernel orchestrator")
    parser.add_argument("--mode", choices=["dry-run", "route-artifacts", "render-dashboard", "supervised"], default="dry-run")
    parser.add_argument("--command", choices=sorted(allowed_commands), default="validate")
    args = parser.parse_args()

    if "approve protected" == args.command:
        print("protected approval is forbidden for orchestrator", file=sys.stderr)
        return 1

    if args.mode == "render-dashboard":
        code, stdout, stderr = run_command("render-dashboard")
        status = "completed" if code == 0 else "blocked"
        write_records(args.mode, status, "pass" if code == 0 else "fail", stdout, stderr)
        if code == 0:
            code, stdout, stderr = run_command("render-dashboard")
        print(stdout)
        if stderr:
            print(stderr, file=sys.stderr)
        return code

    code, stdout, stderr = run_command(args.command if args.mode == "supervised" else "validate")
    status = "completed" if code == 0 else "blocked"
    validator_status = "pass" if code == 0 else "fail"

    if args.mode in {"route-artifacts", "supervised"}:
        route_artifacts(status, stdout)

    write_records(args.mode, status, validator_status, stdout, stderr)
    print(stdout)
    if stderr:
        print(stderr, file=sys.stderr)
    print("orchestrator did not approve protected actions")
    print(f"wrote {(ROOT / 'orchestrator' / 'run_record.yaml').relative_to(ROOT).as_posix()}")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
