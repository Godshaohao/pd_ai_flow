from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTROL = ROOT / ".agent_control"


@dataclass
class Finding:
    level: str
    message: str


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def fenced_yaml(text: str) -> str:
    match = re.search(r"```yaml\s*\n(.*?)\n```", text, re.S)
    return match.group(1) if match else text


def scalar(text: str, key: str) -> str:
    src = fenced_yaml(text)
    match = re.search(rf"(?m)^\s*{re.escape(key)}:\s*(.*)$", src)
    if not match:
        return ""
    value = match.group(1).strip()
    return value.strip('"').strip("'")


def ids(text: str, key: str) -> list[str]:
    return re.findall(rf"(?m)^\s*(?:-\s*)?{re.escape(key)}:\s*([A-Za-z0-9_.:-]+)\s*$", fenced_yaml(text))


def has_key(text: str, key: str) -> bool:
    return bool(re.search(rf"(?m)^\s*{re.escape(key)}\s*:", fenced_yaml(text)))


def require_file(path: Path, findings: list[Finding]) -> bool:
    if not path.exists():
        findings.append(Finding("fail", f"missing file: {path.relative_to(ROOT).as_posix()}"))
        return False
    if path.is_file() and path.stat().st_size == 0:
        findings.append(Finding("fail", f"empty file: {path.relative_to(ROOT).as_posix()}"))
        return False
    return True


def load_control(name: str, findings: list[Finding]) -> str:
    path = CONTROL / name
    if not require_file(path, findings):
        return ""
    return read(path)


def finish(name: str, findings: list[Finding]) -> int:
    fails = [f for f in findings if f.level == "fail"]
    warns = [f for f in findings if f.level == "warning"]
    status = "PASS" if not fails else "FAIL"
    print(f"{name}: {status} ({len(fails)} fail, {len(warns)} warning)")
    for finding in findings:
        print(f"[{finding.level}] {finding.message}")
    return 1 if fails else 0
