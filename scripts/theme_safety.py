#!/usr/bin/env python3
import re


MERMAID_BLOCK_RE = re.compile(r"<pre class=\"mermaid\"[^>]*>.*?</pre>", re.DOTALL | re.IGNORECASE)
TEXT_TAG_WITH_STYLE_RE = re.compile(
    r"<(?P<tag>h[1-6]|p|li|span|div|strong|em|small)\b(?P<before>[^>]*?)\sstyle=(?P<quote>[\"'])(?P<style>.*?)(?P=quote)(?P<after>[^>]*)>",
    re.DOTALL | re.IGNORECASE,
)

SAFE_TEXT_COLOR_PATTERNS = (
    re.compile(r"^var\(", re.IGNORECASE),
    re.compile(r"^color-mix\(", re.IGNORECASE),
)
SAFE_TEXT_COLOR_KEYWORDS = {
    "inherit",
    "initial",
    "unset",
    "revert",
    "revert-layer",
    "currentcolor",
}


def normalize_css_value(value: str) -> str:
    return re.sub(r"\s+", "", value.lower())


def compact_text_preview(text: str, limit: int = 42) -> str:
    stripped = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text)).strip()
    if len(stripped) <= limit:
        return stripped
    return stripped[: limit - 1].rstrip() + "…"


def is_theme_safe_text_color(value: str) -> bool:
    normalized = normalize_css_value(value)
    if normalized in SAFE_TEXT_COLOR_KEYWORDS:
        return True
    return any(pattern.search(normalized) for pattern in SAFE_TEXT_COLOR_PATTERNS)


def sanitize_visible_text_inline_colors(html: str) -> tuple[str, int]:
    """Strip unsafe literal text colors from visible content tags.

    Mermaid source blocks are protected because Mermaid has its own parsing and
    runtime themeing layer.
    """

    mermaid_blocks: list[str] = []

    def stash_mermaid(match: re.Match[str]) -> str:
        mermaid_blocks.append(match.group(0))
        return f"__MERMAID_BLOCK_{len(mermaid_blocks) - 1}__"

    protected = MERMAID_BLOCK_RE.sub(stash_mermaid, html)
    sanitized_count = 0

    def sanitize_tag(match: re.Match[str]) -> str:
        nonlocal sanitized_count

        style = match.group("style")
        declarations = []
        changed = False

        for raw_decl in style.split(";"):
            decl = raw_decl.strip()
            if not decl:
                continue
            if ":" not in decl:
                declarations.append(decl)
                continue

            prop, value = decl.split(":", 1)
            prop_name = prop.strip().lower()
            value_stripped = value.strip()

            if prop_name == "color" and not is_theme_safe_text_color(value_stripped):
                changed = True
                sanitized_count += 1
                continue

            declarations.append(f"{prop.strip()}:{value_stripped}")

        before = match.group("before")
        after = match.group("after")
        tag = match.group("tag")

        if not changed:
            return match.group(0)

        if declarations:
            new_style = "; ".join(declarations) + ";"
            return f"<{tag}{before} style=\"{new_style}\"{after}>"

        return f"<{tag}{before}{after}>"

    protected = TEXT_TAG_WITH_STYLE_RE.sub(sanitize_tag, protected)

    for index, block in enumerate(mermaid_blocks):
        protected = protected.replace(f"__MERMAID_BLOCK_{index}__", block)

    return protected, sanitized_count


def list_unsafe_text_color_literals(html: str, max_items: int = 8) -> list[str]:
    findings: list[str] = []
    protected = MERMAID_BLOCK_RE.sub("", html)

    def infer_inner_text(match: re.Match[str]) -> str:
        tag = match.group("tag").lower()
        closing = f"</{tag}>"
        tail = protected[match.end():]
        closing_index = tail.lower().find(closing)
        if closing_index == -1:
            return compact_text_preview(match.group(0))
        return compact_text_preview(tail[:closing_index])

    def inspect_tag(match: re.Match[str]) -> str:
        if len(findings) >= max_items:
            return match.group(0)

        style = match.group("style")
        tag = match.group("tag").lower()
        for raw_decl in style.split(";"):
            decl = raw_decl.strip()
            if not decl or ":" not in decl:
                continue
            prop, value = decl.split(":", 1)
            if prop.strip().lower() != "color":
                continue
            value_stripped = value.strip()
            if not is_theme_safe_text_color(value_stripped):
                findings.append(f"<{tag}> color={value_stripped} 文本=\"{infer_inner_text(match)}\"")
                break
        return match.group(0)

    TEXT_TAG_WITH_STYLE_RE.sub(inspect_tag, protected)
    return findings


def has_unsafe_text_color_literal(html: str) -> bool:
    """Return True when visible content still contains an unsafe inline text color."""

    found = False

    def inspect_tag(match: re.Match[str]) -> str:
        nonlocal found
        style = match.group("style")
        for raw_decl in style.split(";"):
            decl = raw_decl.strip()
            if not decl or ":" not in decl:
                continue
            prop, value = decl.split(":", 1)
            if prop.strip().lower() != "color":
                continue
            if not is_theme_safe_text_color(value.strip()):
                found = True
                break
        return match.group(0)

    protected = MERMAID_BLOCK_RE.sub("", html)
    TEXT_TAG_WITH_STYLE_RE.sub(inspect_tag, protected)
    return found
