#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8-sig")


def write(path: str, text: str) -> None:
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def skill_names() -> list[str]:
    root = ROOT / ".agents" / "skills"
    return sorted(p.name for p in root.iterdir() if p.is_dir() and (p / "SKILL.md").exists())


def adapter_names() -> list[str]:
    root = ROOT / ".agents" / "adapters"
    return sorted(p.name for p in root.glob("*.yaml"))


def generated_header(platform: str) -> str:
    return (
        f"<!-- generated-by: adapters/generate_adapters.py -->\n"
        f"<!-- platform: {platform} -->\n"
        f"<!-- do-not-edit: generated from AGENTS.md, .agents/skills, .agents/adapters, and platform templates -->\n\n"
    )


def build_agents(platform: str) -> str:
    source = read("AGENTS.md")
    return generated_header(platform) + source


def build_codex_config() -> str:
    return """# generated-by: adapters/generate_adapters.py
# do-not-edit: generated from adapters/codex/config.template.toml
sandbox_mode = "workspace-write"
approval_policy = "on-request"

[profiles.plan]
sandbox_mode = "read-only"
approval_policy = "on-request"

[profiles.review]
sandbox_mode = "read-only"
approval_policy = "on-request"
"""


def build_opencode_json() -> str:
    data = {
        "$schema": "https://opencode.ai/config.json",
        "permission": {
            "*": "ask",
            "read": {
                "*": "allow",
                "*.env": "deny",
                "*.env.*": "deny",
                "*.env.example": "allow",
                "archive/**": "ask",
                "dashboard/rendered/**": "deny",
            },
            "edit": {
                "*": "ask",
                ".agent_control/**": "ask",
                "dashboard/rendered/**": "ask",
                "generated/**": "ask",
            },
            "bash": {
                "*": "ask",
                "pwd": "allow",
                "ls *": "allow",
                "git status*": "allow",
                "git diff*": "allow",
                "git log*": "allow",
                "rg *": "allow",
                "grep *": "allow",
                "find *": "allow",
                "cat *": "allow",
                "python validators/validate_all.py": "allow",
                "python dashboard/render_dashboard.py": "allow",
                "rm *": "deny",
                "git push*": "deny",
                "git clean*": "deny",
            },
            "skill": {
                "*": "allow",
                "release-*": "ask",
                "mcp-*": "ask",
                "experimental-*": "ask",
            },
            "external_directory": {
                "*": "ask",
            },
            "mcp": {
                "unknown": "deny",
                "write_possible": "ask",
                "destructive": "deny",
            },
        },
    }
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def build_skills_manifest(platform: str) -> str:
    skills = "\n".join(f"    - {name}" for name in skill_names())
    adapters = "\n".join(f"    - .agents/adapters/{name}" for name in adapter_names())
    return f"""# generated-by: adapters/generate_adapters.py
platform: {platform}
skill_root: .agents/skills
skills:
{skills}
external_skill_adapters:
{adapters}
adapter_policy:
  open_source_skill_must_not_be_used_naked: true
  required_trust_tier:
    - internal
    - vendored-reviewed
    - external-unreviewed
    - blocked
"""


def expected_outputs() -> dict[str, str]:
    return {
        "generated/codex/AGENTS.md": build_agents("codex"),
        "generated/codex/.codex/config.toml": build_codex_config(),
        "generated/codex/skills_manifest.yaml": build_skills_manifest("codex"),
        "generated/opencode/AGENTS.md": build_agents("opencode"),
        "generated/opencode/opencode.json": build_opencode_json(),
        "generated/opencode/skills_manifest.yaml": build_skills_manifest("opencode"),
    }


def generate() -> None:
    for path, text in expected_outputs().items():
        write(path, text)


def main() -> int:
    generate()
    for path in expected_outputs():
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
