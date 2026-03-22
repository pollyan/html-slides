#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from slide_dom import SlideFragment, parse_fragment
from theme_safety import has_unsafe_text_color_literal


SECTION_RE = re.compile(
    r'<section class="slide"[^>]*id="(?P<id>[^"]+)"[^>]*>(?P<body>.*?)</section>',
    re.DOTALL,
)
CARD_EXTRA_RE = re.compile(r'<div class="card-extra[^"]*"[^>]*>(.*?)</div>', re.DOTALL)
NODE_EXTRA_RE = re.compile(r'<div class="node-extra[^"]*"[^>]*>(.*?)</div>', re.DOTALL)
MERMAID_RE = re.compile(r"<pre class=\"mermaid\"[^>]*>(.*?)</pre>", re.DOTALL)
INTERNAL_METADATA_RE = re.compile(
    r"(领导更新版|更新版|修订版|终稿|最新版|内部讨论稿|讨论稿|内部版|for review|\bv\d+\b)",
    re.IGNORECASE,
)


def parse_sections(raw_html: str) -> list[SlideFragment]:
    sections: list[SlideFragment] = []
    for match in SECTION_RE.finditer(raw_html):
        slide_id = match.group("id")
        body = match.group("body")
        sections.append(SlideFragment(slide_id=slide_id, html=body, dom=parse_fragment(body)))
    return sections


def mermaid_node_count(fragment: SlideFragment) -> int:
    ids: set[str] = set()
    for block in fragment.mermaid_blocks():
        cleaned_lines = []
        for line in block.splitlines():
            line = line.strip()
            if not line or line.startswith("style ") or line.startswith("%"):
                continue
            cleaned_lines.append(line)
        cleaned = "\n".join(cleaned_lines)
        for match in re.finditer(r"\b([A-Za-z][A-Za-z0-9_]*)\s*(?=[\[\(\{])", cleaned):
            node_id = match.group(1)
            if node_id.upper() == "Z" and "..." in cleaned:
                continue
            ids.add(node_id)
    return len(ids)


def text_len(text: str) -> int:
    return len(" ".join(text.split()).strip())


def visible_paragraph_lengths(fragment: SlideFragment) -> list[int]:
    return [
        text_len(text)
        for text in fragment.tag_texts("p", exclude_classes={"card-extra", "node-extra"})
    ]


def family_kind(title: str) -> str | None:
    if "亮点与价值" in title:
        return "insight"
    if any(key in title for key in ("流程", "阶段", "总览", "验证", "实施", "设计")):
        return "process"
    if any(key in title for key in ("对比", "差异", "配置")):
        return "comparison"
    return None


def layout_signature(fragment: SlideFragment) -> str:
    html = fragment.html
    if fragment.count_class("grid-3") > 0 or 'class="grid-3' in html:
        return "grid-3"
    if (fragment.count_class("grid-2") > 0 or 'class="grid-2' in html) and fragment.mermaid_blocks():
        return "grid-2+diagram"
    if fragment.count_class("grid-2") > 0 or 'class="grid-2' in html:
        return "grid-2"
    if fragment.count_class("node-item") >= 4 and fragment.mermaid_blocks():
        return "timeline+diagram"
    if fragment.count_class("node-item") >= 4:
        return "timeline"
    if fragment.mermaid_blocks():
        return "diagram-led"
    return "other"


def add_issue(issues: list[tuple[str, str, str]], level: str, slide: str, message: str) -> None:
    issues.append((level, slide, message))


def load_config(path: Path | None) -> dict:
    if path is None or not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def has_lint_marker(html: str, marker: str) -> bool:
    return f"LINT: {marker}" in html


def title_matches_patterns(title: str, patterns: list[str]) -> bool:
    for pattern in patterns:
        if re.search(pattern, title):
            return True
    return False


def issue_exempt(level: str, slide: str, message: str, config: dict) -> bool:
    exemptions = config.get("issue_exemptions", [])
    if not isinstance(exemptions, list):
        return False

    for item in exemptions:
        if not isinstance(item, dict):
            continue
        exempt_level = item.get("level")
        slide_pattern = item.get("slide_pattern")
        message_pattern = item.get("message_pattern")

        if exempt_level and str(exempt_level).upper() != level.upper():
            continue
        if slide_pattern and not re.search(slide_pattern, slide):
            continue
        if message_pattern and not re.search(message_pattern, message):
            continue
        return True

    return False


def filter_exempt_issues(
    issues: list[tuple[str, str, str]], config: dict
) -> tuple[list[tuple[str, str, str]], list[tuple[str, str, str]]]:
    kept: list[tuple[str, str, str]] = []
    exempted: list[tuple[str, str, str]] = []

    for item in issues:
        if issue_exempt(item[0], item[1], item[2], config):
            exempted.append(item)
        else:
            kept.append(item)

    return kept, exempted


def density_exempt(title: str, html: str, config: dict) -> bool:
    marker_patterns = config.get("density_warning_exempt_markers", [])
    title_patterns = config.get("density_warning_exempt_title_patterns", [])

    if any(has_lint_marker(html, marker) for marker in marker_patterns):
        return True
    if title_matches_patterns(title, title_patterns):
        return True

    # Heuristic fallback for obvious cover / divider pages.
    if "<h1" in html and 'class="grid-2' not in html and 'class="grid-3' not in html:
        return True
    return False


def lint_section(fragment: SlideFragment, issues: list[tuple[str, str, str]], config: dict) -> None:
    html = fragment.html
    title = next(iter(fragment.tag_texts("h2")), "") or fragment.slide_id
    node_items = fragment.count_class("node-item")
    card_extras = fragment.count_class("card-extra")
    node_extras = fragment.count_class("node-extra")
    mermaid_nodes = mermaid_node_count(fragment)
    h3s = fragment.tag_texts("h3")
    h4s = fragment.tag_texts("h4")
    flow_title = any(key in title for key in ("流程", "阶段", "演进", "总览", "路径"))
    hidden_len, visible_len = fragment.text_lengths_by_visibility()
    panel_count = fragment.count_class("glass-panel")
    grid2 = fragment.count_class("grid-2") > 0 or 'class="grid-2' in html
    grid3 = fragment.count_class("grid-3") > 0 or 'class="grid-3' in html
    sparse_density_ok = density_exempt(title, html, config)
    paragraph_lengths = visible_paragraph_lengths(fragment)
    visible_text = fragment.text_content(exclude_classes={"card-extra", "node-extra"})
    visible_no_hidden_or_mermaid = MERMAID_RE.sub("", CARD_EXTRA_RE.sub("", NODE_EXTRA_RE.sub("", html)))
    likely_cover = fragment.has_tag("h1") and not grid2 and not grid3
    visible_headings = " ".join(fragment.tag_texts("h2") + h3s + h4s)
    top_level_adaptive = fragment.count_nodes_with_classes("grid-2", "content-adaptive") > 0 or fragment.count_nodes_with_classes("grid-3", "content-adaptive") > 0
    top_level_fill = fragment.count_nodes_with_classes("grid-2", "content-fill") > 0 or fragment.count_nodes_with_classes("grid-3", "content-fill") > 0
    narrow_sidebar_mermaid = "260px" in html and bool(fragment.mermaid_blocks())

    if likely_cover and INTERNAL_METADATA_RE.search(visible_text):
        add_issue(
            issues,
            "ERROR",
            title,
            "cover slide appears to expose internal drafting metadata (for example `领导更新版` / `修订版` / `v2`) instead of audience-facing cover context",
        )
    elif INTERNAL_METADATA_RE.search(visible_headings):
        add_issue(
            issues,
            "WARN",
            title,
            "visible slide heading appears to expose internal drafting metadata (for example `领导更新版` / `修订版` / `v2`); strip internal revision markers unless the user explicitly asked to show them",
        )

    if has_unsafe_text_color_literal(visible_no_hidden_or_mermaid):
        add_issue(
            issues,
            "WARN",
            title,
            "visible copy still contains an unsafe inline text color literal; use theme tokens instead so theme switching remains readable",
        )

    if re.search(r"\b\d+\([A-Za-z]\)-\d+\b", title):
        add_issue(issues, "ERROR", title, "hybrid continuation numbering like `10(B)-11` is not presentation-natural")

    if re.search(r"\[\s*\d+(?:\.\d+)?\s*-\s*\d+(?:\.\d+)?\s*\]", html):
        add_issue(issues, "ERROR", title, "merged numbered range detected (for example `[ 5.3-5.6 ]`); numbered workflow steps should remain separate")

    if flow_title and mermaid_nodes >= 5 and node_items <= 3:
        add_issue(
            issues,
            "ERROR",
            title,
            f"likely text/diagram granularity mismatch: {node_items} visible node items vs {mermaid_nodes} Mermaid nodes",
        )

    if "流程总览" in title and mermaid_nodes >= 5 and node_items < mermaid_nodes:
        add_issue(
            issues,
            "ERROR",
            title,
            f"overview slide exposes fewer visible stages than the Mermaid diagram ({node_items} vs {mermaid_nodes})",
        )

    if any("、" in h and "和" in h for h in h4s) and mermaid_nodes > node_items:
        add_issue(
            issues,
            "ERROR",
            title,
            "visible heading appears to merge multiple phases while the Mermaid keeps finer-grained stages",
        )

    if any("核心结论" in h for h in h3s) and card_extras:
        add_issue(
            issues,
            "ERROR",
            title,
            "core conclusion panel contains hover-only detail; main conclusion, method path, and landing advice should stay visible",
        )

    if "角色与职责" in title and card_extras >= 2:
        add_issue(
            issues,
            "ERROR",
            title,
            "role-responsibility slide hides too much workflow responsibility detail in hover-only blocks",
        )

    if "亮点与价值" in title and card_extras >= 2:
        add_issue(
            issues,
            "WARN",
            title,
            "insight/takeaway layer may be hidden in hover-only blocks; check whether a source table column such as `启示` became non-visible",
        )

    if any(key in title for key in ("背景与目标", "SDD 的必要性")) and card_extras:
        add_issue(
            issues,
            "WARN",
            title,
            "check whether a definition or causal chain has been reduced to a teaser sentence plus hover detail",
        )

    if "试点选择与切入点" in title and node_items <= 2:
        add_issue(
            issues,
            "WARN",
            title,
            "check whether the framing judgment is missing and only the branch items remain visible",
        )

    if any("流程定位" in h for h in h3s) and node_items >= 4 and (node_extras + card_extras) == 0:
        add_issue(
            issues,
            "WARN",
            title,
            "process/timeline page has no explicit second-layer detail; check whether supporting control points, outputs, or implications were dropped instead of assigned to hover or a continuation slide",
        )

    if flow_title and node_items >= 5 and narrow_sidebar_mermaid:
        add_issue(
            issues,
            "WARN",
            title,
            "dense process continuation page is still using a tall right-side mini-map; prefer `timeline-full`, a compact locator, or a smaller 3-4 node orientation aid instead of a full-height sidebar Mermaid",
        )

    if not sparse_density_ok and hidden_len > max(visible_len * 0.45, 280) and (card_extras + node_extras) >= 2:
        add_issue(
            issues,
            "WARN",
            title,
            "large share of slide text lives in hover-only blocks; check whether important visible copy has been under-filled",
        )

    if not sparse_density_ok and grid3 and panel_count >= 3 and hidden_len > 180 and visible_len < 700:
        add_issue(
            issues,
            "WARN",
            title,
            "three-card layout looks at risk of being visually under-filled while meaningful text is hidden in hover content",
        )

    if not sparse_density_ok and grid2 and panel_count >= 2 and hidden_len > 220 and node_items <= 4 and visible_len < 900:
        add_issue(
            issues,
            "WARN",
            title,
            "two-column layout may have excess empty space relative to the amount of visible text; consider restoring hidden copy or using a denser composition",
        )

    if (
        not sparse_density_ok
        and top_level_fill
        and panel_count >= 2
        and visible_len < 1100
        and not (node_items >= 5 and fragment.mermaid_blocks())
    ):
        add_issue(
            issues,
            "WARN",
            title,
            "top-level grid appears to use `content-fill` too aggressively; prefer an outer `content-adaptive` frame, align peer regions to the tallest one, and reserve fill for inner areas that truly need remaining space",
        )

    if top_level_adaptive and not grid2 and not grid3:
        add_issue(
            issues,
            "WARN",
            title,
            "`content-adaptive` should normally sit on the outer grid/container frame, not on an unrelated inner node",
        )

    if any(length >= 220 for length in paragraph_lengths) and hidden_len < 160 and node_items <= 4:
        add_issue(
            issues,
            "WARN",
            title,
            "visible prose appears document-like rather than presentation-layered; convert long paragraphs into headline/body/reference layers",
        )


def lint_series(
    sections: list[SlideFragment], issues: list[tuple[str, str, str]]
) -> None:
    previous_title = ""
    previous_kind: str | None = None
    previous_signature = ""
    previous_has_mermaid = False

    for fragment in sections:
        body = fragment.html
        title = next(iter(fragment.tag_texts("h2")), "") or fragment.slide_id
        kind = family_kind(title)
        signature = layout_signature(fragment)
        has_mermaid = bool(fragment.mermaid_blocks())

        allow_overview_transition = "总览" in previous_title and kind == "process"

        if previous_kind and kind and previous_kind == kind and not allow_overview_transition:
            if kind == "process" and previous_has_mermaid != has_mermaid:
                add_issue(
                    issues,
                    "WARN",
                    title,
                    f"adjacent {kind} slides drift in diagram usage compared with `{previous_title}`; continuous page families should keep a stable diagram role",
                )
            if kind in {"process", "insight", "comparison"} and previous_signature != signature:
                add_issue(
                    issues,
                    "WARN",
                    title,
                    f"adjacent {kind} slides drift in layout signature compared with `{previous_title}` ({previous_signature} -> {signature}); define the page family before filling pages",
                )

        previous_title = title
        previous_kind = kind
        previous_signature = signature
        previous_has_mermaid = has_mermaid

    first_five = sections[:5]
    if first_five and sum(fragment.count_attr("data-lucide") for fragment in first_five) == 0:
        add_issue(
            issues,
            "WARN",
            "deck",
            "the first five slides contain no Lucide icons; iconography is part of the design language and should usually appear in cover tags, slide titles, or key cards",
        )

    titles = [next(iter(fragment.tag_texts("h2")), "") or fragment.slide_id for fragment in sections]
    mermaid_slide_count = sum(1 for fragment in sections if fragment.mermaid_blocks())
    rich_diagram_candidates = sum(
        1
        for title in titles
        if any(key in title for key in ("流程", "阶段", "总览", "路径", "演进", "组织", "团队", "对比", "定位", "机制"))
    )
    if len(sections) >= 18 and rich_diagram_candidates >= 6 and mermaid_slide_count <= 1:
        add_issue(
            issues,
            "WARN",
            "deck",
            "large structurally rich deck appears to use very few Mermaid diagrams; explicitly re-evaluate process / evolution / organization / comparison candidates instead of defaulting almost everything to text",
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint a generated html-slides deck for high-risk semantic regressions.")
    parser.add_argument("--html", required=True, help="Path to the generated HTML slide deck")
    parser.add_argument(
        "--config",
        help="Optional path to lint_config.json. Defaults to the skill's bundled config if present.",
    )
    args = parser.parse_args()

    html_path = Path(args.html).resolve()
    if not html_path.exists():
        print(f"[ERROR] HTML file not found: {html_path}")
        return 1

    if args.config:
        config_path = Path(args.config).resolve()
    else:
        config_path = Path(__file__).resolve().parents[1] / "lint_config.json"
    config = load_config(config_path)

    raw = html_path.read_text(encoding="utf-8")
    sections = parse_sections(raw)
    if not sections:
        print("[ERROR] No slide sections found in HTML file.")
        return 1

    issues: list[tuple[str, str, str]] = []
    for fragment in sections:
        lint_section(fragment, issues, config)
    lint_series(sections, issues)
    issues, exempted_issues = filter_exempt_issues(issues, config)

    errors = [item for item in issues if item[0] == "ERROR"]
    warns = [item for item in issues if item[0] == "WARN"]

    if issues:
        print(f"linted {len(sections)} slides from {html_path}")
        for level, slide, message in issues:
            print(f"{level}: {slide}: {message}")
    else:
        print(f"linted {len(sections)} slides from {html_path}")
        print("No semantic regression patterns detected.")

    if exempted_issues:
        print(f"Suppressed {len(exempted_issues)} issue(s) via lint_config.json exemptions.")
        for level, slide, message in exempted_issues[:5]:
            print(f"EXEMPT: {level}: {slide}: {message}")
        if len(exempted_issues) > 5:
            print(f"EXEMPT: ... and {len(exempted_issues) - 5} more")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
