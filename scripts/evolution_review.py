#!/usr/bin/env python3
import argparse
import subprocess
import sys
from collections import Counter
from pathlib import Path


def run_linter(html_path: Path, lint_script: Path) -> tuple[int, list[str]]:
    proc = subprocess.run(
        [sys.executable, str(lint_script), "--html", str(html_path)],
        capture_output=True,
        text=True,
    )
    lines = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
    return proc.returncode, lines


def categorize(lines: list[str]) -> tuple[Counter, list[str]]:
    counter: Counter[str] = Counter()
    findings: list[str] = []

    for line in lines:
        if line.startswith("ERROR:") or line.startswith("WARN:"):
            findings.append(line)
            lowered = line.lower()
            if "granularity mismatch" in lowered or "fewer visible stages" in lowered:
                counter["process_overview_granularity"] += 1
            if "merged numbered range" in lowered:
                counter["step_merge"] += 1
            if "role-responsibility slide" in lowered:
                counter["role_matrix_visibility"] += 1
            if "core conclusion panel" in lowered:
                counter["closing_visibility"] += 1
            if "insight/takeaway layer" in lowered:
                counter["insight_table_visibility"] += 1
            if "empty space" in lowered or "under-filled" in lowered:
                counter["density_underfill"] += 1
            if "continuation numbering" in lowered:
                counter["continuation_naming"] += 1
            if "causal chain" in lowered or "teaser sentence" in lowered:
                counter["argument_visibility"] += 1
            if "second-layer detail" in lowered or "control points" in lowered:
                counter["depth_assignment"] += 1

    return counter, findings


def template_suggestions(counter: Counter[str]) -> list[str]:
    suggestions: list[str] = []
    if counter["process_overview_granularity"] > 0:
        suggestions.append("Consider a dedicated template for `流程总览 / 多阶段总览` pages that pairs a full visible stage list with a matching overview Mermaid.")
    if counter["role_matrix_visibility"] > 0:
        suggestions.append("Consider a dedicated `role-matrix-expanded` template for tables like `角色 / 定位 / 职责`, so workflow duties remain visible without hover overload.")
    if counter["insight_table_visibility"] > 0:
        suggestions.append("Consider a dedicated insight-table template that shows both `具体体现` and `启示` layers visibly in paired blocks.")
    if counter["density_underfill"] > 1:
        suggestions.append("Consider a denser comparison template for low-item-count two-column or three-card pages to reduce empty space without hiding copy.")
    if counter["depth_assignment"] > 0:
        suggestions.append("Consider reinforcing slide-blueprint guidance so each page explicitly assigns supporting depth to visible, hover, diagram, or continuation instead of letting it disappear.")
    return suggestions


def rule_suggestions(counter: Counter[str]) -> list[str]:
    suggestions: list[str] = []
    if counter["step_merge"] > 0:
        suggestions.append("Strengthen the anti-merge rule for numbered workflow steps and keep the merged-range lint enabled.")
    if counter["closing_visibility"] > 0:
        suggestions.append("Keep reinforcing the rule that conclusion pages must expose `结论 + 方法路径 + 落地建议` visibly.")
    if counter["continuation_naming"] > 0:
        suggestions.append("Keep continuation-title rules strict; mixed numbering should remain a hard failure.")
    if counter["argument_visibility"] > 0:
        suggestions.append("Continue refining the rule that definitions and causal chains should not collapse into teaser copy plus hover detail.")
    if counter["depth_assignment"] > 0:
        suggestions.append("Strengthen the blueprint-review requirement so every slide explicitly decides the destination of second-layer supporting information.")
    return suggestions


def user_feedback_prompts(counter: Counter[str]) -> list[str]:
    prompts: list[str] = []
    if counter["density_underfill"] > 0:
        prompts.append("这次最影响你观感的是页面空白偏多，还是正文被折叠得太早？")
    if counter["process_overview_granularity"] > 0:
        prompts.append("流程总览页你更偏好“完整阶段列表 + 导图并列”，还是拆成总览页和分阶段页？")
    if counter["insight_table_visibility"] > 0:
        prompts.append("像“亮点 / 启示”这种页面，你更希望两层信息同时可见，还是保留一层 hover 展开？")
    if counter["depth_assignment"] > 0:
        prompts.append("你更希望像“关键产出 / 控制点”这类第二层信息默认放进 hover，还是优先拆成续页？")
    return prompts[:3]


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize lint findings into template/rule/user-feedback evolution suggestions.")
    parser.add_argument("--html", required=True, help="Path to the generated HTML deck")
    args = parser.parse_args()

    html_path = Path(args.html).resolve()
    if not html_path.exists():
        print(f"[ERROR] HTML file not found: {html_path}")
        return 1

    skill_dir = Path(__file__).resolve().parents[1]
    lint_script = skill_dir / "scripts" / "lint_slides.py"

    _, lines = run_linter(html_path, lint_script)
    counter, findings = categorize(lines)

    print(f"Evolution review for: {html_path}")
    print()

    if not findings:
        print("No lint findings detected. No clear evolution action suggested.")
        return 0

    print("Top findings:")
    for item in findings[:10]:
        print(f"- {item}")

    print()
    print("Template opportunities:")
    template_items = template_suggestions(counter)
    if template_items:
        for item in template_items:
            print(f"- {item}")
    else:
        print("- No strong new-template candidate detected from current findings.")

    print()
    print("Skill rule opportunities:")
    rule_items = rule_suggestions(counter)
    if rule_items:
        for item in rule_items:
            print(f"- {item}")
    else:
        print("- No new rule tightening suggested beyond current lint coverage.")

    print()
    print("Focused user-feedback prompts:")
    prompts = user_feedback_prompts(counter)
    if prompts:
        for item in prompts:
            print(f"- {item}")
    else:
        print("- No focused follow-up question suggested.")

    print()
    print("User-visible wrap-up:")
    print("- After delivery, summarize the top 1-3 candidate improvements in plain Chinese.")
    print("- Then ask: `你是否需要我把这些经验沉淀到 skill 里？`")
    print("- Then ask: `你是否还有其他希望我记住的偏好或经验？`")
    print("- Treat every template/rule/lint change above as a proposal until the user confirms.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
