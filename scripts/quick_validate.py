#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def require(text: str, needle: str, label: str, errors: list[str]) -> None:
    if needle not in text:
        errors.append(f"missing {label}: {needle}")


def forbid(text: str, pattern: str, label: str, errors: list[str]) -> None:
    if pattern in text:
        errors.append(f"stale {label}: {pattern}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lightweight regression checks for the html-slides skill."
    )
    parser.add_argument(
        "--skill-dir",
        help="Path to the html-slides skill directory. Defaults to the script parent.",
    )
    args = parser.parse_args()

    skill_dir = Path(args.skill_dir).resolve() if args.skill_dir else Path(__file__).resolve().parents[1]
    files = {
        "skill": skill_dir / "SKILL.md",
        "layouts": skill_dir / "layout-patterns.md",
        "practices": skill_dir / "best-practices.md",
        "boilerplate": skill_dir / "boilerplate.md",
        "design_system": skill_dir / "design-system.md",
        "template": skill_dir / "assets" / "template.html",
        "styles": skill_dir / "assets" / "styles.css",
        "asset_manifest": skill_dir / "assets" / "asset_manifest.json",
        "runtime_shared": skill_dir / "assets" / "runtime" / "shared.js",
        "runtime_mermaid": skill_dir / "assets" / "runtime" / "mermaid.js",
        "runtime_reveal": skill_dir / "assets" / "runtime" / "reveal-manager.js",
        "runtime_navigation": skill_dir / "assets" / "runtime" / "navigation-manager.js",
        "runtime_compact": skill_dir / "assets" / "runtime" / "compact-preview.js",
        "runtime_fullscreen": skill_dir / "assets" / "runtime" / "fullscreen-manager.js",
        "runtime_theme": skill_dir / "assets" / "runtime" / "theme-manager.js",
        "runtime_editor": skill_dir / "assets" / "runtime" / "slide-editor.js",
        "runtime_app": skill_dir / "assets" / "runtime" / "app.js",
        "themes": skill_dir / "assets" / "themes.json",
        "lint_config": skill_dir / "lint_config.json",
        "build": skill_dir / "scripts" / "build.py",
        "lint": skill_dir / "scripts" / "lint_slides.py",
        "theme_safety": skill_dir / "scripts" / "theme_safety.py",
        "slide_dom": skill_dir / "scripts" / "slide_dom.py",
        "regression_smoke": skill_dir / "scripts" / "run_regression_smoke.py",
        "evolution": skill_dir / "scripts" / "evolution_review.py",
        "evals": skill_dir / "evals" / "evals.json",
        "sample_manifest": skill_dir / "samples" / "regression_manifest.json",
        "sample_adaptive": skill_dir / "samples" / "adaptive-grid.partial.html",
        "sample_timeline": skill_dir / "samples" / "timeline-depth.partial.html",
        "sample_metadata": skill_dir / "samples" / "metadata-icons.partial.html",
    }

    errors: list[str] = []
    for label, path in files.items():
        if not path.exists():
            errors.append(f"missing required file: {label} -> {path}")

    if errors:
        print("html-slides quick validation failed:")
        for err in errors:
            print(f"  - {err}")
        return 1

    skill_text = read_text(files["skill"])
    layout_text = read_text(files["layouts"])
    practices_text = read_text(files["practices"])
    boilerplate_text = read_text(files["boilerplate"])
    design_system_text = read_text(files["design_system"])
    template_text = read_text(files["template"])
    build_text = read_text(files["build"])

    for needle, label in [
        ("semantic fidelity + presentation clarity", "goal-function rewrite"),
        ("Pattern Composition", "pattern composition section"),
        ("Presentation Decomposition", "presentation decomposition phase"),
        ("Blueprint Review（强制确认）", "blueprint review phase"),
        ("wireframe", "wireframe review requirement"),
        ("page skeleton, not a tag inventory", "wireframe quality rule"),
        ("Do not over-compress the content plan", "blueprint detail rule"),
        ("box edges", "wireframe ascii structure rule"),
        ("If the page is two-column or three-column, the wireframe must visibly show those columns", "wireframe column rule"),
        ("The content plan must preserve enough detail", "blueprint semantic detail rule"),
        ("风险提醒", "risk reminder requirement"),
        ("Phase gates are mandatory", "phase-gate hard rule"),
        ("Diagram Candidate Pass", "diagram candidate pass rule"),
        ("你是否需要我把这些经验沉淀到 skill 里", "user-visible evolution confirmation"),
        ("你是否还有其他希望我记住的偏好或经验", "user-visible preference follow-up"),
        ("页面家族规则", "page-family rules"),
        ("Diagram Role Rules", "diagram-role rules"),
        ("stable rectangular content frame", "alignment strategy principle"),
        ("content-visibility check", "content visibility checklist"),
        ("column-preservation check", "table column checklist"),
        ("consistency check", "text-mermaid consistency checklist"),
        ("quick_validate.py", "validator wiring"),
        ("lint_slides.py", "result linter wiring"),
        ("lint_config.json", "lint config wiring"),
        ("evolution_review.py", "evolution review wiring"),
        ("run_regression_smoke.py", "regression smoke wiring"),
        ("assets/template.html", "runtime source-of-truth guidance"),
        ("assets/asset_manifest.json", "asset manifest guidance"),
        ("samples/regression_manifest.json", "regression sample guidance"),
        ("All review content must be in Chinese", "Chinese review content rule"),
    ]:
        require(skill_text, needle, label, errors)

    for stale in [
        "write_to_file",
        "run_command",
        "Use Broadly and Aggressively",
    ]:
        forbid(skill_text, stale, "workflow wording", errors)

    for stale in [
        "NN(A). 流程标题",
        "Each card expands on hover via accordion.",
        "悬停展开的完整详情，保留原文所有信息。",
    ]:
        forbid(layout_text, stale, "layout example", errors)

    for stale in [
        "NN(A)` and `NN(B)",
        "Mermaid Diagrams (Use Aggressively)",
    ]:
        forbid(practices_text, stale, "best-practices wording", errors)

    require(practices_text, "Visibility Hierarchy Rules", "visibility hierarchy guidance", errors)
    require(practices_text, "Cross-Representation Consistency", "cross-representation guidance", errors)
    require(practices_text, "Continuation Slide Naming", "continuation naming guidance", errors)
    require(practices_text, "Presentation Layering Protocol", "presentation layering guidance", errors)
    require(practices_text, "Page Family Rules", "page family guidance", errors)
    require(practices_text, "Diagram Choice Decision", "diagram choice decision guidance", errors)
    require(practices_text, "Alignment Strategy", "alignment strategy guidance", errors)

    require(layout_text, "Page Family First", "layout family-first guidance", errors)
    require(layout_text, "Minimum information budget", "layout information budget guidance", errors)
    require(layout_text, "content-adaptive", "adaptive alignment guidance", errors)
    require(layout_text, "content-fill", "fill alignment guidance", errors)

    require(boilerplate_text, "Source of truth", "boilerplate source-of-truth note", errors)
    require(design_system_text, "source of truth", "design system source-of-truth note", errors)

    for needle, label in [
        ("template.html", "build template injection"),
        ("styles.css", "build styles injection"),
        ("runtime", "build runtime injection"),
        ("themes.json", "build theme bundle injection"),
        ("asset_manifest.json", "build asset manifest injection"),
    ]:
        require(build_text, needle, label, errors)

    for needle, label in [
        ('id="editToggle"', "edit toggle"),
        ('id="pdfBtn"', "pdf button"),
        ('id="navDots"', "nav dots"),
        ('id="fsToggle"', "fullscreen button"),
        ('<!-- CONTENT_INJECT -->', "content injection marker"),
    ]:
        require(template_text, needle, label, errors)

    styles_text = read_text(files["styles"])
    for needle, label in [
        (".content-adaptive", "adaptive alignment utility"),
        (".content-fill", "fill alignment utility"),
        (".cards-centered", "card centering utility"),
    ]:
        require(styles_text, needle, label, errors)

    try:
        asset_manifest = json.loads(read_text(files["asset_manifest"]))
    except json.JSONDecodeError as exc:
        errors.append(f"invalid asset_manifest.json: {exc}")
        asset_manifest = {}

    if isinstance(asset_manifest, dict):
        runtime_modules = asset_manifest.get("runtime_modules")
        if not isinstance(runtime_modules, list) or not runtime_modules:
            errors.append("asset_manifest.json must declare a non-empty runtime_modules list")
        default_tokens = asset_manifest.get("default_css_tokens")
        if not isinstance(default_tokens, dict) or "--title-size" not in default_tokens:
            errors.append("asset_manifest.json must declare default_css_tokens including --title-size")

    try:
        evals = json.loads(read_text(files["evals"]))
    except json.JSONDecodeError as exc:
        errors.append(f"invalid evals.json: {exc}")
        evals = {}

    try:
        lint_config = json.loads(read_text(files["lint_config"]))
    except json.JSONDecodeError as exc:
        errors.append(f"invalid lint_config.json: {exc}")
        lint_config = {}

    if isinstance(lint_config, dict):
        if "issue_exemptions" not in lint_config:
            errors.append("missing lint_config.json key: issue_exemptions")
        elif not isinstance(lint_config.get("issue_exemptions"), list):
            errors.append("lint_config.json key `issue_exemptions` must be a list")

    if isinstance(evals, dict):
        eval_items = evals.get("evals", [])
        if len(eval_items) < 4:
            errors.append("expected at least 4 eval cases in evals.json")
        joined_expected = "\n".join(item.get("expected_output", "") for item in eval_items if isinstance(item, dict))
        for needle, label in [
            ("must not collapse testing steps 5.3-5.6", "testing-step regression eval"),
            ("same semantic granularity", "text-mermaid consistency eval"),
            ("workflow responsibilities visibly", "role-matrix visibility eval"),
            ("directly visible", "closing conclusion visibility eval"),
            ("takeaway column", "insight-table visibility eval"),
            ("presentation-ready", "presentation layering eval"),
            ("same layout family", "page family eval"),
            ("silently disappearing", "second-layer carry-forward eval"),
        ]:
            if needle not in joined_expected:
                errors.append(f"missing eval coverage: {label}")

    try:
        sample_manifest = json.loads(read_text(files["sample_manifest"]))
    except json.JSONDecodeError as exc:
        errors.append(f"invalid regression_manifest.json: {exc}")
        sample_manifest = {}

    if isinstance(sample_manifest, dict):
        sample_cases = sample_manifest.get("cases", [])
        if not isinstance(sample_cases, list) or len(sample_cases) < 3:
            errors.append("expected at least 3 regression smoke cases")

    if errors:
        print("html-slides quick validation failed:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("html-slides quick validation passed.")
    print(f"Checked skill at: {skill_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
