# 🎯 html-slides

> Turn documents, plans, PRDs, proposals, and research notes into **premium browser-native HTML slide decks** — with **semantic fidelity, checkpointed generation, and validation-backed delivery**.

`html-slides` is not a generic “text-to-slides” prompt.
It is a **presentation generation system for agents**: it reads structured source material, preserves the real logic of the document, and turns it into polished HTML presentations that are ready to present, edit, and iterate.

Instead of flattening content into shallow bullet lists, `html-slides` is designed to keep what actually matters:

- arguments and conclusions
- exact numbers and metrics
- process stages and role boundaries
- table semantics and comparison dimensions
- causal logic, decision paths, and supporting depth

The result is a deck that feels like a **designed presentation**, not a document screenshot or an over-compressed summary.

---

## ✨ Why It’s Different

### Semantic-first, not template-first
Most slide generators summarize too aggressively and lose the structure of the original material.
`html-slides` uses a semantic decomposition workflow to separate:

- **Headline layer** — what the page is really saying
- **Visible body layer** — what should stay directly visible on the slide
- **Reference depth layer** — supporting detail that can stay visible, fold into hover depth, or move to continuation slides

This makes the deck easier to present **without sacrificing meaning**.

### Checkpointed generation, not blind one-shot output
The skill enforces a reviewable generation pipeline:

```text
Source Text
→ Presentation Decomposition
→ Slide Plan Confirmation
→ Blueprint Review
→ HTML Generation
→ Validation & Lint
→ Delivery
```

That means structure is reviewed before code is generated. You can catch wrong grouping, weak page pacing, or missing emphasis early — before a large deck goes off track.

### Fixed premium design, not style drift
The visual system is intentionally fixed: **Dark Night Bonfire**.

No style picker. No mood survey. No random aesthetic drift between runs.

This gives the project three advantages:

- more consistent output quality
- less prompt overhead
- better engineering control over layout, hierarchy, and readability

### Browser-native runtime, not export-only slides
Every deck is delivered as pure **HTML/CSS/JS** with built-in presentation behavior:

- fullscreen-ready presentation
- editable runtime mode
- keyboard navigation
- hover-reveal / accordion depth
- theme switching
- spotlight-style visual focus

You do not need PowerPoint, Google Slides, or a vendor-specific runtime.

### Engineered delivery, not prompt-only magic
`html-slides` includes build scripts, validators, result-level linting, and regression smoke checks.

This is important: the project does not rely on “the model usually does something decent”.
It adds **quality gates** that defend against common failure modes in generated decks.

---

## 🧠 What You Get

When the skill works end-to-end, you get:

- a polished HTML slide deck with a premium visual system
- presentation-ready visible hierarchy instead of document-shaped density
- interactive supporting depth without hiding the core argument
- adaptive layouts chosen for information structure, not just visual symmetry
- theme-safe output across dark / light / high-contrast runtime themes
- editable slides that can still be refined after generation

---

## 🎨 Visual Identity: “Dark Night Bonfire”

The design language is intentionally fixed to ensure output quality and coherence.

| Element | Value |
|---|---|
| Background | Deep Navy `#0B1120` |
| Accent | Hermès Orange `#F2994A` |
| Secondary | Cream Gold `#E6D5B8` |
| Body Text | Slate Gray `#94A3B8` |
| Runtime Goal | High contrast, premium tone, presentation-safe |

The fixed design system is a feature, not a limitation.
It keeps decks coherent and lets the generation logic focus on **information architecture** rather than endless style negotiation.

---

## 🔧 How It Works

### Standard Pipeline

```text
Source Document
→ Read & Decompose
→ Slide Plan
→ User Confirm
→ Blueprint Review
→ User Confirm
→ Generate HTML
→ Validate & Lint
→ Deliver
```

### Why the checkpoint flow matters

Before HTML is generated, the user sees:

1. a **slide-by-slide plan**
2. a **page-by-page blueprint review**

This helps ensure:

- important page structure is correct before coding
- diagrams are used only where they genuinely improve understanding
- key conclusions do not disappear into hover-only content
- continuation slides are created when density demands them
- the final deck matches the intended speaking flow

A simple “continue” should not silently skip structural review. That guardrail is built into the skill.

---

## 🏗️ Technical Design Highlights

This repository is valuable not only because it produces nice-looking slides, but because it encodes **hard-won design and generation constraints** into the system.

### 1. Semantic decomposition pipeline
The skill does not move directly from raw prose to HTML.
It first converts source content into presentation layers, so the output is optimized for how slides are consumed and presented.

This is one of the biggest quality levers in the project.

### 2. Layout selection by information structure
Layouts are chosen based on content shape:

- parallel comparison
- staged process
- dense table semantics
- role matrix
- diagram-led explanation
- mixed narrative + visual pages

This avoids the common failure mode of forcing everything into the same few templates.

### 3. Slide-family consistency
When multiple consecutive pages explain the same structural pattern — for example a multi-page process, comparison series, or repeated matrix — the skill treats them as a **page family**.

That means it tries to keep:

- grid logic
- diagram placement
- card hierarchy
- titling rhythm
- emphasis logic

consistent across those pages.

This matters a lot for presentation pacing.

### 4. Diagram roles instead of random Mermaid usage
Mermaid support is deliberate, not decorative.
The system distinguishes between diagram roles such as:

- **mini-map**
- **primary flow**
- **relationship map**
- **supporting diagram**

This prevents Mermaid from becoming noisy duplication or awkward side-column clutter.

### 5. Theme-safe rendering rules
Slides are generated under strict theme-safety constraints:

- avoid hardcoded visible text colors
- rely on semantic classes and design tokens
- preserve readability under multiple built-in themes
- keep runtime theme switching safe for real usage

This is a major usability advantage over decks that only look correct in one theme.

### 6. Runtime interaction system
The generated deck is not a dead export. It includes runtime behaviors such as:

- keyboard navigation
- fullscreen presentation
- edit mode
- hover depth
- accordion expansion
- spotlight dimming

These features make the deck practical in real meetings, not just attractive in screenshots.

### 7. Validation-backed generation
The repository includes an explicit quality safety net:

- `scripts/build.py` — final deck assembly
- `scripts/quick_validate.py` — skill-level regression and integrity checks
- `scripts/lint_slides.py` — result-level semantic and structural linting
- `scripts/run_regression_smoke.py` — smoke protection for critical sample behaviors
- `scripts/evolution_review.py` — post-run reflection on reusable improvements

This moves the project closer to an engineering system than a prompt demo.

---

## ✅ What the Validators Protect Against

The quality gates exist because slide generation has repeatable failure modes.
This project explicitly guards against issues like:

- semantic over-compression
- merged process stages that should stay distinct
- hidden core conclusions inside hover-only blocks
- text/diagram granularity mismatch
- under-filled slides with too much meaning hidden off-screen
- metadata leakage such as `v2`, `for review`, `修订版`
- theme-breaking hardcoded visible colors
- overflow that should have become continuation slides

In other words: the system does not just try to generate something pretty — it tries to generate something **defensible**.

---

## 📸 Demo Gallery Ideas

A strong repo page should show visual proof, not just explain concepts.
I recommend adding a dedicated gallery section with at least these screenshots:

1. **Cover slide** — premium first impression
2. **Process / timeline slide** — show page-family rhythm and flow clarity
3. **Comparison slide** — show semantic chunking and contrast structure
4. **Diagram-led slide** — show Mermaid integrated into the design language
5. **High-density information slide** — prove the system can stay readable under real content pressure
6. **Theme switch comparison** — the same slide under Dark / Light / High Contrast

Recommended section title:

```md
## 🖼️ Gallery
```

With image blocks like:

```md
![Cover demo](./docs/screenshots/demo-cover.png)
![Process demo](./docs/screenshots/demo-process.png)
![Comparison demo](./docs/screenshots/demo-comparison.png)
![Theme switch demo](./docs/screenshots/demo-theme-switch.png)
```

If possible, add one short GIF demonstrating:

- slide navigation
- theme switching
- edit mode
- hover expansion

That will communicate the runtime advantage immediately.

---

## 🧪 Suggested Showcase Demo Decks

If you want screenshots that really sell the project, create one or two dedicated showcase decks instead of relying only on random real outputs.

### Demo Option A: AI Product Strategy Review
Good for showing:

- premium cover
- roadmap pages
- capability architecture
- KPI / ROI blocks
- risk and decision structure

### Demo Option B: Agent-Driven Engineering Platform
Good for showing:

- process families
- role collaboration
- system topology
- phased delivery
- governance and validation pages

### Demo Option C: Enterprise Knowledge Workflow Upgrade
Good for showing:

- before / after comparisons
- layered process diagrams
- role-responsibility matrices
- implementation roadmap
- measurable outcomes

These demo decks do not need to be real customer material — they just need to be structurally rich and visually convincing.

---

## 🎯 Best Use Cases

Use `html-slides` when you need to turn source material like:

- PRDs and product specs
- design proposals and architecture notes
- project plans and milestone decks
- research summaries and internal memos
- strategy documents and executive updates

into a **boardroom-ready HTML presentation** with stronger narrative structure and more reliable visual output.

---

## 🚀 Quick Start

### For AI agents

Install the skill, then ask your agent to convert structured source material into a deck.

Example prompt:

> Use `html-slides` to turn this PRD into a presentation. Keep the process stages explicit, preserve all KPI numbers, and use diagrams only where they improve comprehension.

### For repository contributors

Core files:

```text
SKILL.md                # Orchestrator and workflow rules
layout-patterns.md      # Layout contracts and reusable page shapes
best-practices.md       # Typography, density, hover, overflow, diagram guidance
design-system.md        # Visual system and design tokens
assets/                 # Runtime template, styles, themes, and JS behavior
scripts/                # Build, validate, lint, smoke, evolution review
samples/                # Regression protection fixtures
```

---

## 📂 Repository Structure

```text
html-slides/
├── SKILL.md
├── design-system.md
├── layout-patterns.md
├── best-practices.md
├── boilerplate.md
├── assets/
│   ├── template.html
│   ├── styles.css
│   ├── themes.json
│   └── ...
├── scripts/
│   ├── build.py
│   ├── quick_validate.py
│   ├── lint_slides.py
│   ├── run_regression_smoke.py
│   └── evolution_review.py
├── samples/
├── evals/
└── agents/
```

---

## ⚙️ Non-Negotiable Design Constraints

The project encodes several hard rules because they materially improve final quality:

1. **Every slide fits the viewport** — overflow must split into continuation slides
2. **Core argument stays visible** — hover depth is for secondary detail, not the page thesis
3. **Typography hierarchy must be obvious** — titles and local headings should dominate body text
4. **Semantic granularity must survive** — distinct phases, roles, or dimensions should not be merged away
5. **Theme safety is mandatory** — avoid visible hardcoded colors that break runtime switching
6. **Blank space is a failure mode** — if a page has room, restore visible meaning before hiding detail

---

## 🤝 Contributing

If you want to extend or improve the project:

1. Preserve the fixed visual identity
2. Treat semantic fidelity as more important than cosmetic symmetry
3. Run validation and smoke checks before publishing changes
4. Prefer stronger reusable rules over ad-hoc prompt patches

This repository is strongest when it behaves like a **presentation engine with guardrails**, not a bag of prompts.

---

## 📄 License

MIT — use freely. Attribution appreciated.

---

*Built for agents that need slide decks to be both beautiful and structurally correct.*
