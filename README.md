# 🎯 html-slides

> Transform any document, plan, or proposal into stunning HTML slide presentations — with zero design skills required.

`html-slides` is an AI-powered slide generation skill that takes your raw text content and produces professional, presentation-ready HTML slide decks. The visual style is **fixed** — Deep Navy + Hermès Orange + Cream Gold — giving every deck a premium, consistent brand feel without manual design work.

---

## ✨ What It Does

- 📄 **Document to Slides** — Feed it a PRD, design doc, project plan, or proposal text. It analyzes the content structure and auto-generates a slide-by-slide narrative.
- 🎨 **Fixed Premium Style** — Every deck looks like it was hand-designed. No style selection needed. Just focus on content.
- 📐 **Semantic Fidelity** — All facts, numbers, evidence, and decision logic from your source are preserved. Nothing gets lost in translation.
- 🖥️ **Browser-Native** — Pure HTML/CSS/JS. Works offline. No PowerPoint, no Google Slides, no dependencies.
- 🔄 **Interactive Depth** — Hover-reveal panels, accordion expansions, spotlight dimming. Primary content stays visible; secondary depth is one hover away.
- 🌙 **Theme-Safe** — Every deck ships with 3 built-in themes (Dark / Light / High Contrast) so your audience always gets readable slides.

---

## 🎨 Visual Style: "Dark Night Bonfire"

| Element | Value |
|---------|-------|
| Background | Deep Navy `#0B1120` |
| Accent | Hermès Orange `#F2994A` |
| Secondary | Cream Gold `#E6D5B8` |
| Body Text | Slate Gray `#94A3B8` |
| Font | System Stack (native performance) |

---

## 🔧 How It Works

### Standard Pipeline

```
Source Document → Read & Decompose → Slide Plan (Blueprint) → User Confirm → Generate HTML → Validate → Deliver
```

Every generation goes through a **structured review checkpoint** at the slide-plan stage. You see a low-fidelity wireframe blueprint before any HTML is generated. This ensures:
- Semantic chunking matches your intent
- Diagrams are placed where they genuinely aid understanding
- No critical content gets buried or lost

### No Skipping Unless You Say So

Phase gates are **mandatory**. Even if you say "continue" or "generate HTML", the skill pauses at key checkpoints to confirm direction. This prevents wasted generations on misaligned decks.

---

## 📂 Repository Structure

```
html-slides/
├── SKILL.md              # Main orchestrator (this is what agents read)
├── design-system.md      # CSS variables, tokens, Mermaid config
├── layout-patterns.md     # 8 layout types with HTML templates
├── best-practices.md      # Typography, overflow, interaction rules
├── boilerplate.md        # Shell template reference
├── assets/               # Runtime CSS, JS, themes
├── scripts/               # Build, validate, evolve tools
├── samples/               # Regression smoke tests
└── agents/               # Agent config files
```

---

## 🚀 Quick Start

### For AI Agents (OpenClaw, Codex, Claude Code)

```bash
# Install via ClawHub
clawhub install html-slides

# Or manually place in your skills directory
cp -r html-slides ~/.openclaw/skills/
```

Then prompt your agent:

> "用 html-slides 把这份 PRD 转成幻灯片"

### For Developers

```bash
# Extract and run the build script
python scripts/build.py --input your-doc.md --output deck.html
```

---

## 🧪 Validation & Quality

Every generated deck is smoke-tested against:

| Test | What It Checks |
|------|----------------|
| Theme Safety | Content readable under Dark / Light / High Contrast |
| Adaptive Layout | No content overflow on standard viewport (1280×720) |
| Timeline Depth | Nested timeline rendering without truncation |
| Iconography | Lucide icons present and correctly sized |
| Metadata Strip | No internal labels (`v2`, `for review`) leak into slides |

Run validation:

```bash
python scripts/quick_validate.py --deck deck.html
```

---

## 🎯 When to Use

- **PRD / Spec Review** — Turn your product requirement doc into a boardroom-ready deck in seconds
- **Architecture Decision** — Generate slides from ADRs, RFCs, or design proposals
- **Project Plans** — Convert milestone plans into stakeholder presentations
- **Research Summaries** — Transform long-form research into digestible slide narratives
- **Meeting Notes** — Turn structured discussions into actionable slide decks

---

## ⚙️ Design Constraints (Non-Negotiable)

1. **Every slide = exactly 100vh** — No scrolling within slides. Overflow splits into continuation slides.
2. **No hardcoded colors in content** — All colors come from CSS variables for theme-switching safety.
3. **Edit + Fullscreen always included** — Every deck ships with both.
4. **Typography hierarchy is obvious** — Card titles must visually dominate adjacent body copy.
5. **Blank space is a failure** — If a slide has room, expand visible copy or split the structure.

---

## 📖 Read First (For Agents)

Before using this skill, read these files in order:

1. `SKILL.md` — Thin orchestrator that coordinates all phases
2. `design-system.md` — The color/token/component system (CSS source of truth)
3. `layout-patterns.md` — 8 layout types with structural HTML templates
4. `best-practices.md` — Typography and overflow rules
5. `assets/` — Runtime module reference (source of truth for JS behavior)

---

## 🤝 Contributing

This skill is designed for **presentation fidelity** above all else. If you want to contribute:

1. Run `python scripts/run_regression_smoke.py` — All regression tests must pass
2. Validate against `samples/regression_manifest.json` — Never break existing behaviors
3. Keep the visual style **fixed** — Do not add color/font options. Style is a feature.

---

## 📄 License

MIT — Use freely. Attribution appreciated.

---

*Built with precision for agents who care about getting presentations right.*
