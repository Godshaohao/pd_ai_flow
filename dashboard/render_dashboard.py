#!/usr/bin/env python3
from __future__ import annotations

import html
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTROL = ROOT / ".agent_control"


SOURCE_FILES = [
    "CONTEXT_INDEX.md",
    "STATE.md",
    "PROGRESS.md",
    "TASKS.md",
    "DECISION_LOG.md",
    "EXPLORATION_MAP.md",
    "EVIDENCE.md",
    "ANGLE_REVIEW.md",
    "HUMAN_REVIEW_QUEUE.md",
    "REVIEW_DECISION.md",
    "VALIDATION_SUMMARY.md",
    "SKILL_RUN_LOG.md",
    "SKILL_ADAPTERS.md",
    "PARALLEL_GROUP_CARD.md",
    "WORKER_RESULT_BRIEF.md",
    "MCP_REGISTRY.md",
    "MCP_AUDIT_LOG.md",
    "ORCHESTRATOR_RUN_RECORD.md",
    "HANDOFF.md",
    "CHECKPOINT.md",
]


def read(name: str) -> str:
    path = CONTROL / name
    return path.read_text(encoding="utf-8-sig") if path.exists() else ""


def scalar(text: str, key: str) -> str:
    match = re.search(rf"(?m)^\s*{re.escape(key)}:\s*(.*)$", text)
    return match.group(1).strip().strip('"').strip("'") if match else ""


def count_matches(text: str, pattern: str) -> int:
    return len(re.findall(pattern, text, flags=re.I))


def esc(text: str) -> str:
    return html.escape(text or "")


def panel(panel_id: str, title: str, subtitle: str, body: str, source: str, badge: str = "") -> str:
    badge_html = f'<span class="badge">{esc(badge)}</span>' if badge else ""
    return f"""
<section class="panel" id="{esc(panel_id)}" data-title="{esc(title)}">
  <div class="panel-head">
    <div>
      <h2>{esc(title)}</h2>
      <p>{esc(subtitle)}</p>
    </div>
    {badge_html}
  </div>
  <div class="source-ref">Source: <code>{esc(source)}</code></div>
  <pre>{esc(body.strip())}</pre>
</section>
"""


def main() -> int:
    artifacts = {name: read(name) for name in SOURCE_FILES}
    context = artifacts["CONTEXT_INDEX.md"]
    review = artifacts["REVIEW_DECISION.md"]
    validation = artifacts["VALIDATION_SUMMARY.md"]
    angle = artifacts["ANGLE_REVIEW.md"]
    mcp = artifacts["MCP_REGISTRY.md"]
    adapters = artifacts["SKILL_ADAPTERS.md"]
    generated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    source_paths = [CONTROL / name for name in SOURCE_FILES if (CONTROL / name).exists()]
    freshness = "fresh" if source_paths else "unknown"

    summary_cards = [
        ("当前目标", scalar(context, "current_goal")),
        ("当前阶段", scalar(context, "current_phase")),
        ("风险等级", scalar(context, "risk_level")),
        ("下一步", scalar(context, "next_single_action")),
        ("Review", scalar(review, "decision")),
        ("验证状态", scalar(validation, "status")),
        ("人审数量", scalar(artifacts["HUMAN_REVIEW_QUEUE.md"], "must_review_count") or "0"),
        ("Adapter 数", str(count_matches(adapters, r"external_skill_ref:"))),
        ("MCP 写能力", str(count_matches(mcp, r"write_possible|destructive"))),
        ("Critical Minority", scalar(angle, "critical_minority")),
    ]
    cards = "\n".join(
        f'<div class="card"><span>{esc(label)}</span><strong>{esc(value or "未设置")}</strong></div>'
        for label, value in summary_cards
    )

    panels = [
        ("current-state", "Current State", "当前状态、阶段、风险和 truth root。", artifacts["STATE.md"], ".agent_control/STATE.md", scalar(context, "risk_level")),
        ("next-action", "Next Single Action", "Controller 确认后的正式下一步，不等同于 skill 建议。", context, ".agent_control/CONTEXT_INDEX.md", "Controller"),
        ("active-decisions", "Active Decisions", "当前 active decision 摘要。", context, ".agent_control/CONTEXT_INDEX.md", "decision"),
        ("decision-chain", "Decision Chain", "正式决策链，append-only。", artifacts["DECISION_LOG.md"], ".agent_control/DECISION_LOG.md", "append-only"),
        ("exploration-map", "Exploration Map", "候选路线、否定路线和 retained unknowns。", artifacts["EXPLORATION_MAP.md"], ".agent_control/EXPLORATION_MAP.md", "unknowns"),
        ("angle-review", "Angle Review Summary", "多角度审查结果。", angle, ".agent_control/ANGLE_REVIEW.md", scalar(angle, "status")),
        ("critical-minority", "Critical Minority", "少数但关键的反对意见必须保留。", scalar(angle, "critical_minority"), ".agent_control/ANGLE_REVIEW.md", "minority"),
        ("weakest-evidence", "Weakest Evidence", "当前最弱证据，避免过早 PASS。", scalar(angle, "weakest_evidence"), ".agent_control/ANGLE_REVIEW.md", "evidence"),
        ("human-review", "Human Review Queue", "必须人审的问题和数量。", artifacts["HUMAN_REVIEW_QUEUE.md"], ".agent_control/HUMAN_REVIEW_QUEUE.md", "HITL"),
        ("validator-status", "Validator Status", "所有 validator 的当前摘要。", validation, ".agent_control/VALIDATION_SUMMARY.md", scalar(validation, "status")),
        ("skill-runs", "Skill Runs", "Skill 运行记录，只显示建议，不当作正式决策。", artifacts["SKILL_RUN_LOG.md"], ".agent_control/SKILL_RUN_LOG.md", "skill"),
        ("skill-adapters", "Open-source Skill Trust Tier", "外部 skill 替代关系、trust tier 和 gate。", adapters, ".agent_control/SKILL_ADAPTERS.md", "adapter"),
        ("worker-board", "Worker Board", "并行 worker 状态、只读策略和 brief。", artifacts["PARALLEL_GROUP_CARD.md"] + "\n\n" + artifacts["WORKER_RESULT_BRIEF.md"], ".agent_control/PARALLEL_GROUP_CARD.md + WORKER_RESULT_BRIEF.md", "read-only"),
        ("mcp-status", "MCP Tool Status", "MCP registry、approval、audit 和 output trust。", mcp + "\n\n" + artifacts["MCP_AUDIT_LOG.md"], ".agent_control/MCP_REGISTRY.md + MCP_AUDIT_LOG.md", "MCP"),
        ("orchestrator-run", "Orchestrator Run", "Orchestrator run manifest/record，不批准 protected action。", artifacts["ORCHESTRATOR_RUN_RECORD.md"], ".agent_control/ORCHESTRATOR_RUN_RECORD.md", "O0-O4"),
        ("review-decision", "Review Decision", "Review Gate 当前结论。", review, ".agent_control/REVIEW_DECISION.md", scalar(review, "decision")),
        ("progress", "Progress", "当前轮次进展和 decision_candidates。", artifacts["PROGRESS.md"], ".agent_control/PROGRESS.md", "progress"),
        ("handoff", "Handoff", "短交接，只引用 artifact。", artifacts["HANDOFF.md"], ".agent_control/HANDOFF.md", "handoff"),
    ]
    panel_html = "\n".join(panel(*item) for item in panels)
    nav = "\n".join(f'<a href="#{esc(pid)}">{esc(title)}</a>' for pid, title, *_ in panels)
    source_list = "\n".join(f"<code>.agent_control/{esc(name)}</code>" for name in SOURCE_FILES)
    rendered = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Engineering Agent Control Kernel v2.1 控制面</title>
  <style>
    :root {{
      color-scheme: dark;
      --bg: #07111f;
      --panel: #0f1c2f;
      --panel2: #14243b;
      --card: #10243a;
      --text: #e7eef8;
      --muted: #94a9c2;
      --line: #283c58;
      --accent: #48d1c8;
      --gold: #f4c95d;
      --red: #ff7b7b;
    }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0;
      font-family: "Microsoft YaHei", "Segoe UI", Arial, sans-serif;
      background: linear-gradient(135deg, #07111f 0%, #0b1728 54%, #101826 100%);
      color: var(--text);
      letter-spacing: 0;
    }}
    header {{
      padding: 28px 32px 18px;
      border-bottom: 1px solid var(--line);
      background: rgba(7, 17, 31, .88);
      position: sticky;
      top: 0;
      z-index: 10;
      backdrop-filter: blur(10px);
    }}
    h1 {{ margin: 0 0 8px; font-size: 28px; }}
    .sub {{ color: var(--muted); line-height: 1.6; max-width: 1100px; }}
    .truth {{ color: var(--gold); font-weight: 700; }}
    .toolbar {{ display: flex; gap: 12px; align-items: center; margin-top: 16px; flex-wrap: wrap; }}
    input {{
      width: min(520px, 100%);
      padding: 11px 12px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: #091827;
      color: var(--text);
    }}
    .status-pill {{ border: 1px solid var(--line); padding: 8px 10px; border-radius: 8px; color: var(--muted); }}
    .cards {{ display: grid; grid-template-columns: repeat(5, minmax(150px, 1fr)); gap: 12px; padding: 20px 32px; }}
    .card {{ min-height: 90px; padding: 14px; border: 1px solid var(--line); background: var(--card); border-radius: 8px; }}
    .card span {{ display: block; color: var(--muted); font-size: 13px; margin-bottom: 10px; }}
    .card strong {{ display: block; font-size: 15px; line-height: 1.35; word-break: break-word; }}
    main {{ display: grid; grid-template-columns: 280px 1fr; gap: 18px; padding: 0 32px 32px; }}
    aside {{ position: sticky; top: 132px; align-self: start; border: 1px solid var(--line); border-radius: 8px; background: rgba(15, 28, 47, .92); padding: 14px; max-height: calc(100vh - 150px); overflow: auto; }}
    aside h2 {{ margin: 0 0 12px; font-size: 15px; }}
    aside a {{ display: block; color: var(--accent); text-decoration: none; padding: 6px 0; border-bottom: 1px solid rgba(40, 60, 88, .5); }}
    aside code {{ display: block; margin: 7px 0; color: var(--muted); white-space: normal; word-break: break-word; font-size: 12px; }}
    .panel {{ border: 1px solid var(--line); background: rgba(15, 28, 47, .92); border-radius: 8px; margin-bottom: 14px; overflow: hidden; }}
    .panel[hidden] {{ display: none; }}
    .panel-head {{ display: flex; justify-content: space-between; gap: 12px; padding: 14px 16px; border-bottom: 1px solid var(--line); background: var(--panel2); }}
    .panel h2 {{ margin: 0; font-size: 18px; }}
    .panel p {{ margin: 5px 0 0; color: var(--muted); line-height: 1.5; }}
    .badge {{ align-self: start; border: 1px solid var(--line); color: var(--gold); border-radius: 8px; padding: 6px 8px; font-size: 12px; white-space: nowrap; }}
    .source-ref {{ color: var(--muted); padding: 10px 16px; border-bottom: 1px solid rgba(40, 60, 88, .55); font-size: 13px; }}
    pre {{ margin: 0; padding: 16px; white-space: pre-wrap; word-break: break-word; color: #dbe8f6; line-height: 1.55; font-family: "JetBrains Mono", Consolas, monospace; font-size: 13px; }}
    footer {{ color: var(--muted); border-top: 1px solid var(--line); padding: 18px 32px 28px; }}
    @media (max-width: 1100px) {{
      .cards {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
      main {{ grid-template-columns: 1fr; }}
      aside {{ position: static; max-height: none; }}
      header {{ position: static; }}
    }}
  </style>
</head>
<body>
  <header>
    <h1>Engineering Agent Control Kernel v2.1 控制面</h1>
    <div class="sub">单页多板块 Dashboard。<span class="truth">HTML 不是事实源</span>，所有结论以 `.agent_control/` Markdown / YAML artifact 为准。Generated: <code>{esc(generated)}</code></div>
    <div class="toolbar">
      <input id="search" placeholder="搜索面板内容，例如 MCP / evidence / next_single_action / adapter">
      <span class="status-pill">Freshness: {esc(freshness)}</span>
      <span class="status-pill">Sources: {len(source_paths)}</span>
    </div>
  </header>
  <section class="cards">{cards}</section>
  <main>
    <aside>
      <h2>导航</h2>
      {nav}
      <h2 style="margin-top:16px">Source Refs</h2>
      {source_list}
    </aside>
    <div id="panels">{panel_html}</div>
  </main>
  <footer>Dashboard 只负责看得清，不负责当真相；任何写回都必须经过 Controller Review。</footer>
  <script>
    const search = document.getElementById('search');
    const panels = Array.from(document.querySelectorAll('.panel'));
    search.addEventListener('input', () => {{
      const q = search.value.trim().toLowerCase();
      panels.forEach(panel => {{
        panel.hidden = q && !panel.textContent.toLowerCase().includes(q);
      }});
    }});
  </script>
</body>
</html>
"""
    out = ROOT / "dashboard" / "rendered" / "control_panel.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(rendered, encoding="utf-8")
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
