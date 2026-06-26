#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

VALID_TRUST_TIERS = {"internal", "vendored-reviewed", "external-unreviewed", "blocked"}
VALID_REPLACEMENT_LEVELS = {
    "adopt_with_adapter",
    "direct_with_adapter",
    "direct_for_github_actions",
    "partial_adapter",
    "supporting_lens",
    "learn_with_adapter",
    "blocked",
}


def q(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def slugify(value: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()
    return slug[:90] or "external-skill"


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def list_yaml(items: list[str], indent: int = 4) -> str:
    if not items:
        return " " * indent + "- \"\""
    return "\n".join(" " * indent + f"- {q(item)}" for item in items)


def scalar(text: str, key: str) -> str:
    match = re.search(rf"(?m)^\s*{re.escape(key)}:\s*(.*)$", text)
    if not match:
        return ""
    return match.group(1).strip().strip('"').strip("'")


def list_block(text: str, key: str) -> list[str]:
    match = re.search(rf"(?m)^  {re.escape(key)}:\s*\n((?:    - .*\n?)*)", text)
    if not match:
        return []
    values: list[str] = []
    for line in match.group(1).splitlines():
        item = line.strip()
        if item.startswith("- "):
            values.append(item[2:].strip().strip('"').strip("'"))
    return values


def adapter_text(args: argparse.Namespace) -> str:
    validators = args.validator or ["validate_skill_adapter"]
    return f"""skill_adapter:
  internal_skill_name: {args.internal_skill_name}
  external_skill_ref: {q(args.external_skill_ref)}
  source: {args.source}
  replacement_level: {args.replacement_level}
  trust_tier: {args.trust_tier}
  allowed_use:
{list_yaml(args.allowed_use)}
  forbidden_use:
{list_yaml(args.forbidden_use)}
  required_gates:
{list_yaml(args.required_gate)}
  validators:
{list_yaml(validators)}
"""


def adapter_records() -> list[dict[str, object]]:
    records: list[dict[str, object]] = []
    for path in sorted((ROOT / ".agents" / "adapters").glob("*.yaml")):
        text = path.read_text(encoding="utf-8-sig")
        records.append(
            {
                "path": rel(path),
                "internal_skill_name": scalar(text, "internal_skill_name"),
                "external_skill_ref": scalar(text, "external_skill_ref"),
                "source": scalar(text, "source"),
                "replacement_level": scalar(text, "replacement_level"),
                "trust_tier": scalar(text, "trust_tier"),
                "allowed_use": list_block(text, "allowed_use"),
                "forbidden_use": list_block(text, "forbidden_use"),
                "required_gates": list_block(text, "required_gates"),
                "validators": list_block(text, "validators"),
            }
        )
    return records


def render_skill_adapters(records: list[dict[str, object]]) -> str:
    lines = ["# SKILL_ADAPTERS", "", "```yaml", "skill_adapters:"]
    for record in records:
        lines.extend(
            [
                f"  - adapter_card: {q(str(record['path']))}",
                f"    internal_skill_name: {record['internal_skill_name']}",
                f"    external_skill_ref: {q(str(record['external_skill_ref']))}",
                f"    source: {record['source']}",
                f"    replacement_level: {record['replacement_level']}",
                f"    trust_tier: {record['trust_tier']}",
                "    allowed_use:",
            ]
        )
        lines.extend(f"      - {q(str(item))}" for item in record["allowed_use"])  # type: ignore[index]
        lines.append("    forbidden_use:")
        lines.extend(f"      - {q(str(item))}" for item in record["forbidden_use"])  # type: ignore[index]
        lines.append("    required_gates:")
        lines.extend(f"      - {q(str(item))}" for item in record["required_gates"])  # type: ignore[index]
        lines.append("    validators:")
        lines.extend(f"      - {q(str(item))}" for item in record["validators"])  # type: ignore[index]
        lines.append("")
    lines.append("```")
    return "\n".join(lines).rstrip() + "\n"


def run_generate() -> None:
    subprocess.run([sys.executable, "adapters/generate_adapters.py"], cwd=ROOT, check=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create an external skill adapter and refresh generated manifests.")
    parser.add_argument("--internal-skill-name", required=True)
    parser.add_argument("--external-skill-ref", required=True)
    parser.add_argument("--source", required=True)
    parser.add_argument("--replacement-level", required=True, choices=sorted(VALID_REPLACEMENT_LEVELS))
    parser.add_argument("--trust-tier", required=True, choices=sorted(VALID_TRUST_TIERS))
    parser.add_argument("--allowed-use", action="append", default=[])
    parser.add_argument("--forbidden-use", action="append", default=[])
    parser.add_argument("--required-gate", action="append", default=["skill_adapter_gate"])
    parser.add_argument("--validator", action="append", default=["validate_skill_adapter"])
    parser.add_argument("--adapter-name", default="")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--no-generate", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    skill_file = ROOT / ".agents" / "skills" / args.internal_skill_name / "SKILL.md"
    if not skill_file.exists():
        print(f"missing internal skill: {rel(skill_file)}", file=sys.stderr)
        return 2
    if not args.allowed_use or not args.forbidden_use:
        print("--allowed-use and --forbidden-use are required at least once", file=sys.stderr)
        return 2

    adapter_name = args.adapter_name or slugify(args.external_skill_ref)
    adapter_path = ROOT / ".agents" / "adapters" / f"{adapter_name}.yaml"
    text = adapter_text(args)

    if args.dry_run:
        print(f"DRY RUN would write: {rel(adapter_path)}")
        print(text)
        return 0

    adapter_path.parent.mkdir(parents=True, exist_ok=True)
    adapter_path.write_text(text, encoding="utf-8")
    summary_path = ROOT / ".agent_control" / "SKILL_ADAPTERS.md"
    summary_path.write_text(render_skill_adapters(adapter_records()), encoding="utf-8")
    if not args.no_generate:
        run_generate()
    print(rel(adapter_path))
    print(rel(summary_path))
    if not args.no_generate:
        print("generated/codex/skills_manifest.yaml")
        print("generated/opencode/skills_manifest.yaml")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
