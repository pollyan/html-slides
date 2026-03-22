#!/usr/bin/env python3
import argparse
import json
import os
from theme_safety import list_unsafe_text_color_literals, sanitize_visible_text_inline_colors


def css_rule(selector: str, declarations: dict[str, str]) -> str:
    body = "\n".join(f"    {name}: {value};" for name, value in declarations.items())
    return f"{selector} {{\n{body}\n}}"


def load_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_theme_css(theme_bundle: dict, asset_manifest: dict) -> str:
    themes = theme_bundle["themes"]
    default_key = theme_bundle["default"]
    default_theme = themes[default_key]["vars"].copy()
    default_theme.update(asset_manifest.get("default_css_tokens", {}))

    blocks = [css_rule(":root", default_theme)]
    for key, theme in themes.items():
        if key == default_key:
            continue
        blocks.append(css_rule(f'html[data-theme="{key}"]', theme["vars"]))
    return "\n\n".join(blocks)


def build_theme_js_bundle(theme_bundle: dict) -> str:
    js_themes = {}
    for key, theme in theme_bundle["themes"].items():
        js_themes[key] = {
            "label": theme["label"],
            "hint": theme["hint"],
            "bg": theme["vars"]["--bg-dark"],
            "accent": theme["vars"]["--accent-blue"],
            "mermaid": theme["mermaid"]
        }
    return json.dumps({"default": theme_bundle["default"], "themes": js_themes}, ensure_ascii=False, indent=2)


def load_runtime_script(assets_dir: str, asset_manifest: dict) -> str:
    runtime_dir = os.path.join(assets_dir, "runtime")
    if os.path.isdir(runtime_dir):
        ordered_files = asset_manifest.get("runtime_modules", [])
        chunks = []
        for name in ordered_files:
            path = os.path.join(runtime_dir, name)
            with open(path, "r", encoding="utf-8") as f:
                chunks.append(f.read())
        return "\n\n".join(chunks)

    with open(os.path.join(assets_dir, "main.js"), "r", encoding="utf-8") as f:
        return f.read()


def main():
    parser = argparse.ArgumentParser(description="Assemble HTML presentation from partial slides.")
    parser.add_argument("--content", required=True, help="Path to the generated slides HTML partial")
    parser.add_argument("--title", default="演示标题 — 副标题", help="Presentation title")
    parser.add_argument("--output", required=True, help="Path to save the final HTML file")

    args = parser.parse_args()

    skill_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    assets_dir = os.path.join(skill_dir, "assets")
    asset_manifest = load_json(os.path.join(assets_dir, "asset_manifest.json"))

    with open(os.path.join(assets_dir, "template.html"), "r", encoding="utf-8") as f:
        template = f.read()

    with open(os.path.join(assets_dir, "styles.css"), "r", encoding="utf-8") as f:
        styles = f.read()

    script = load_runtime_script(assets_dir, asset_manifest)

    theme_bundle = load_json(os.path.join(assets_dir, "themes.json"))

    with open(args.content, "r", encoding="utf-8") as f:
        content = f.read()

    unsafe_samples = list_unsafe_text_color_literals(content, max_items=5)
    content, sanitized_count = sanitize_visible_text_inline_colors(content)
    styles = styles.replace("/* THEME_CSS_INJECT */", build_theme_css(theme_bundle, asset_manifest))
    script = script.replace(
        "/* THEME_DATA_INJECT */ { default: 'bonfire-dark', themes: {} }",
        build_theme_js_bundle(theme_bundle)
    )

    final_html = template.replace('{{TITLE}}', args.title) \
                         .replace('/* CSS_INJECT */', styles) \
                         .replace('/* JS_INJECT */', script) \
                         .replace('<!-- CONTENT_INJECT -->', content)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(final_html)

    print(f"\n✅ Presentation built successfully and saved to: {args.output}")
    if sanitized_count:
        print(f"🛡️ Theme-safe build sanitized {sanitized_count} inline text-color declaration(s).")
        if unsafe_samples:
            print("   命中示例：")
            for sample in unsafe_samples:
                print(f"   - {sample}")
            remaining = sanitized_count - len(unsafe_samples)
            if remaining > 0:
                print(f"   - 其余 {remaining} 处已省略，可继续用 lint 或源片段定位。")


if __name__ == "__main__":
    main()
