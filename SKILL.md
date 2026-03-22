---
name: html-slides
description: >-
  Generate premium browser-native HTML slide decks from documents, plans,
  proposals, PRDs, architecture notes, and research summaries. This skill is
  built for semantic fidelity: it preserves arguments, exact numbers, named
  entities, process stages, decision logic, and table meaning instead of
  flattening source material into generic summaries. Use when a user wants a
  polished presentation generated from source text with a fixed high-end design
  system, mandatory slide-plan and blueprint checkpoints, adaptive layouts,
  interactive depth, built-in edit/fullscreen support, theme-safe rendering,
  and validation-backed delivery.
metadata:
  pattern: generator+pipeline+reviewer
  interaction: multi-turn-checkpointed
  output-format: html
---

# html-slides Skill

Generate a professional HTML slide presentation from a document or proposal text.
The visual style is **fixed**: "Dark Night Bonfire" — deep navy + Hermès orange + cream gold.
No style selection. No mood survey.

The goal is **semantic fidelity + presentation clarity**:
- preserve the source document's argument, evidence, numbers, named entities, and decision logic
- transform document prose into a slide-worthy narrative with visible emphasis, summarization layers, and supporting depth
- produce a result that looks exactly like `guanglianda-poc-slides-v2.html`

## Pattern Composition

This skill is a composed skill, not a single-pattern skill:

- **Generator**: it produces a reusable presentation artifact from a stable design system and reusable layout assets
- **Pipeline**: it enforces a strict sequence: read source -> decompose -> plan -> confirm -> generate -> validate -> evolve
- **Blueprint checkpoint**: after slide planning, it pauses again with a low-fidelity, page-by-page blueprint review before any HTML is generated
- **Reviewer**: it performs result-level linting before delivery
- **Inversion (lightweight)**: it pauses at explicit checkpoints (slide plan confirmation, major structural realignment) instead of guessing silently

Treat `SKILL.md` as the thin orchestrator. Heavy detail belongs in:
- `layout-patterns.md` for layout contracts
- `best-practices.md` for transformation rules
- `assets/*` for runtime truth
- `scripts/*` for build / validate / evolve behavior
- `samples/*` for fixed regression smoke decks that protect critical behaviors

## Core Principles

1. **Preserve meaning, not document-shaped density.** The deck must preserve every fact, number, qualifier, and argumentative step that matters, but the visible layer should read like a presentation, not like a pasted document page.
2. **Edit + Fullscreen are mandatory.** Every generated HTML must include both. See `boilerplate.md`.
3. **Fixed design system.** Colors, fonts, components are defined in `design-system.md`. Do not deviate from the color/font/token system — but layout structure is yours to invent.
4. **Viewport fitting is non-negotiable.** Every slide must be exactly `100vh`. Content that overflows
   must be split into continuation slides, never truncated.
5. **Hover capability is built into the runtime.** Accordion expand on `.node-item` and `.glass-panel`, plus spotlight
   dimming via CSS `:has()`, are available everywhere. Use them for secondary depth, not as an excuse to hide the page's main point.
6. **Typography hierarchy must be obvious.** Card titles and timeline subheads (`h3` / `h4`) must always read larger and stronger than adjacent body copy. Never let a local heading appear smaller than `.dense-text`.
7. **Semantic chunking beats visual symmetry.** Never merge multiple named phases, team types, principles, or evaluation dimensions into a coarser visible bucket just to make a layout cleaner. If the source names 5 stages, show 5 visible stages or split across slides.
8. **Blank space is a failure mode.** If a slide still has obvious spare vertical space, first expand visible copy, restore hidden detail, enlarge the primary diagram, or split the semantic structure more finely. Do not ship a sparse slide with collapsed text.
9. **Core argument visibility beats hover neatness.** Definitions, thesis statements, closing conclusions, causal chains, and decision criteria should remain directly visible whenever possible. Hover content is for secondary depth, not for the main point of the slide.
10. **Multiple representations must agree.** If a slide contains both text and Mermaid for the same structure, they must preserve the same semantic granularity. Do not show 3 grouped phases in text while drawing 6 phases in the diagram.
11. **Deck coherence beats single-slide cleverness.** Consecutive slides in the same sequence (for example, multiple process pages or multi-page comparison sections) should share a stable layout language unless there is a strong presentation reason to break it.
12. **Diagrams need a role.** Every Mermaid or visual diagram must be explicitly treated as one of: `mini-map`, `primary flow`, `relationship map`, or `supporting diagram`. Do not add diagrams just because structure exists in the source.
13. **Alignment must preserve a stable rectangular content frame.** First make the slide's main content area form a stable rectangle under the title. That outer frame should usually be **adaptive in height and vertically centered** in the slide. In multi-column or multi-panel pages, use the tallest parallel element as the ruler and align the other peer elements to that height so the whole frame reads as one rectangle. Treat `content-fill` as an inner-space tool, not the default outer-frame strategy.
14. **Iconography is part of the slide language, not an optional afterthought.** Lucide icons should be used deliberately to improve scanning and hierarchy on cover slides, slide titles, section headers, badges, or key cards. Do not strip the deck down to icon-less text blocks unless the page has a strong reason to stay typographically minimal.
15. **Blueprint review is mandatory.** Before generating HTML, every slide must be shown to the user as a low-fidelity blueprint that includes a wireframe and the page's visible / depth / visual decisions.
16. **All user-facing review content should be in Chinese.** If an English technical term is truly helpful, present the Chinese first and append the English in parentheses.
17. **Do not surface internal drafting metadata anywhere in visible slide copy by default.** Source filenames, working-status labels, and revision markers such as `领导更新版`、`修订版`、`终稿`、`内部讨论稿`、`v2`、`for review` are internal control metadata, not audience-facing presentation content, unless the user explicitly asks to show them.
18. **Theme switching safety is mandatory.** Generated slide content must remain readable under all built-in runtime themes. Do not hardcode visible text colors in slide HTML, and do not rely on fixed white text or fixed dark text in content markup.
19. **Phase gates are mandatory.** A simple request such as `继续` / `开始生成` / `直接出 HTML` does **not** waive the slide-plan confirmation or the Blueprint Review. Only skip a checkpoint if the user explicitly says they want to skip that checkpoint.
20. **Diagram candidate evaluation is mandatory on rich decks.** For longer or structurally rich decks, do not let Mermaid usage happen by chance. Explicitly evaluate where diagrams would materially improve understanding, then keep only the best few.

---

## Phase 0: Load Supporting Files

Before doing anything, read these files:
- `assets/template.html` — runtime HTML shell (source of truth for final wrapper)
- `assets/styles.css` — runtime CSS (source of truth for generated deck styling)
- `assets/asset_manifest.json` — asset assembly manifest (runtime module order + default injected design tokens)
- `assets/themes.json` — runtime theme bundle (single source of truth for built-in themes, swatches, and Mermaid theme data)
- `assets/runtime/*.js` — runtime interaction modules (source of truth for compact / accordion / editor / theme / navigation behavior)
- `scripts/build.py` — final assembly script that injects assets into the deck
- `scripts/slide_dom.py` — shared structured fragment parser for slide-aware linting and future HTML analysis
- `scripts/run_regression_smoke.py` — fixed build+lint smoke runner for sample decks
- `design-system.md` — CSS variables, all component CSS, Mermaid config
- `layout-patterns.md` — 8 slide layout types with HTML templates
- `best-practices.md` — Typography, overflow prevention, interaction rules
- `boilerplate.md` — reference mirror of the shell for reading convenience; if it disagrees with `assets/*`, treat `assets/*` as the source of truth
- `samples/regression_manifest.json` + `samples/*.partial.html` — fixed regression smoke inputs that protect theme safety, adaptive layout, timeline depth, iconography, and metadata stripping

---

## Phase 1: Slide Plan

Read the user's source document carefully. **Actively look for opportunities to clarify structure visually, including Mermaid when it genuinely improves understanding.**

### 1A. Presentation Decomposition (Required Before Planning)

Before choosing slide layouts, decompose each source section into three presentation layers:

1. **Headline layer** — the one-sentence judgment / definition / takeaway that should be visible immediately
2. **Visible body layer** — the 2-4 key points, steps, dimensions, or comparisons that a presenter can comfortably speak from
3. **Reference depth layer** — the supporting detail, longer original wording, qualifiers, or citations that may remain visible if there is room, or move into hover-only detail when truly secondary

This is the core conversion step from **document prose** to **presentation narrative**.
Do not plan slide layouts before this decomposition is complete.

### 1A-1. Source Metadata Sanitization (Required Before Planning)

Before writing any slide title, subtitle, tag, or visible body line, inspect the source for **internal drafting markers** and separate them from audience-facing content.

Treat the following as **internal metadata by default**:
- source filenames and folder names
- revision / workflow markers such as `领导更新版`、`修订版`、`终稿`、`最新版`、`讨论稿`、`内部版`、`v2`、`v3`、`for review`
- operational notes such as `待确认`、`供内部讨论`、`会后补充`

Default behavior:
- keep them available for your own working context
- do **not** place them into any visible slide copy
- do **not** echo them in slide titles, subtitles, tags, summary lines, side labels, or body copy

Only surface such metadata when:
- the user explicitly asks to show the revision state, or
- the revision state itself is part of the presentation message

On the cover, prefer:
- the presentation title
- the client / business unit name
- the report occasion or one-line positioning

Do not default to:
- raw source filename fragments
- internal workflow labels
- drafting-stage labels that would look unprofessional in a business presentation

Never start from “how do I fit this paragraph on the slide?” Start from:
- what must be visible to understand the page
- what should be visible to make the page persuasive
- what can remain as supporting depth

Then output a **Slide Plan Table** — one pass, all slides, in this exact format. **Goal: identify which parts of the text need visible structure, which need concise presenter-facing summaries, and which deserve a diagram role.**

### 1A-2. Diagram Candidate Pass (Required Before Plan Output)

Before finalizing the slide plan, explicitly scan the source for **diagram-worthy structures**.

At minimum, evaluate candidates in these categories when they exist:
- overall process / staged path
- evolution path / maturity ladder
- organization or role relationship structure
- comparison / positioning / quadrant-like structure
- system topology / dependency relationship

Rules:
- On a rich deck (for example 15+ slides, multiple sections, or multiple process/comparison blocks), do **not** let the final plan end up with only one Mermaid page unless you have a clear reason.
- You are not required to diagram everything. The standard is **few but deliberate**, not “as many as possible”.
- It is acceptable to keep a page text-led, but not acceptable to skip diagram candidacy entirely.
- Record the chosen diagram role mentally in the plan and make it explicit later in Blueprint Review under `图形化表达（Visual）`.

```
| 页码 | 主题 | 布局类型 | 主要内容点 |
|------|------|----------|-----------|
| 1    | 封面 | title-hero（标题封面） | 项目全称 + AI 工具名 + 一句话定位 |
| 2    | 背景与目标 | grid-3-cards（三卡并列） | 目标1：验证提效；目标2：ROI；目标3：质量底线 |
| 3    | 试点范围 | grid-2-split（双栏分区） | 左:项目选型+架构拓扑Mermaid; 右:基准人天+联调甄别机制 |
...
```

**布局命名规则：**

在给用户展示分页计划时，`布局类型` 一列必须使用：

`布局代号（中文名）`

例如：
- `title-hero（标题封面）`
- `grid-3-cards（三卡并列）`
- `grid-2-split（双栏分区）`
- `process-overview（流程总览）`
- `role-matrix-expanded（角色职责展开）`

不要只写英文代号，否则用户难以直观理解版式。

**布局设计原则（最重要）：先从内容结构和页面家族出发，再决定布局。**

`layout-patterns.md` 中提供了若干参考布局，但它们只是**灵感库，不是约束**。你应当：
1. **首先**判断这页内容的信息本质（并列关系？层级关系？时序关系？对比关系？数据密集？叙事为主？）
2. **然后**判断现有布局是否恰好合适 — 如果合适，直接复用
3. **如若不合适，自由发明适合这页内容的布局** — 混合组合、拉伸比例、创造新结构皆可

**页面家族规则（新增硬规则）：**
1. 如果连续 2 页或以上在表达同一类结构（例如流程阶段续页、亮点续页、对比续页、风险续页），先定义它们的**页面家族**，再逐页填内容。
2. 同一家族页面默认应共享以下要素：
   - 栅格结构
   - 标题命名方式
   - 图表位置
   - 卡片层级
   - 强调色逻辑
3. 不要让 `09` 是左流程右图、`10` 是左流程右图、`11` 变成四宫格、`12` 又变成别的布局。对演示者和观众来说，这会破坏连续阅读。
4. 只有当该页的信息本质发生明显变化时，才允许打破家族一致性。

**分页语义检查（新增硬规则）：**
1. 如果原文存在明确枚举的阶段、角色、团队类型、原则、指标维度、风险类别，默认每一项都应成为一个**可见的独立视觉单元**，而不是被合并成更粗的摘要块。
2. 如果某页仍有明显空白，不要继续合并内容；优先把被合并的语义单元重新拆开，或恢复更多正文为可见文本。
3. 像“知识准备 / 规划分析 / 方案设计 / 开发实施 / 测试验证 / 代码评审与闭环”这类显式阶段，不能为了版面整齐而合并成 3 个大块；必须保持阶段语义颗粒度。
4. 像“短期 / 中期 / 长期”“产品型团队 / 项目制团队”这类并列概念，若每列只有少量信息，不应做成大面积空白卡片；应改用更贴合内容密度的布局，或让可见文本占据更多空间。
5. 如果原文是“定义 + 解释”“结论 + 方法路径 + 落地要求”“原因 + 后果”这类论证链，不得只把第一句放在明面上、把真正的论点藏进 hover。应优先保持论证链完整可见，必要时拆页。
6. 如果原文是表格，先判断每一列是否都承载独立语义。像“角色 / 核心定位 / 在 SDD 流程中的主要职责”“亮点 / 具体体现 / 启示”这类多列分析表，不能只保留第一列或第二列；必须让每一列的信息在可见布局中得到对应表达，可同页展开或拆成续页。
7. 如果原文结构是“前置总判断 + 若干原因/分支/错误选择”，不要只保留后面的分支项；前置总判断也必须在页面可见区表达出来，否则页面会失去结论导向。
8. 续页命名必须自然、稳定、面向演示。使用 `11. 标题（续）`、`11A. 标题` 或直接拆成新的顺序页码；不要生成 `10(B)-11` 这种混合编号。
9. 连续流程页、连续亮点页、连续对比页要先定义统一布局，再复制结构生成，不要逐页重新发明。

| 内容本质 | 推荐思路 |
|--------|--------|
| 封面 / 章节过渡 | `title-hero（标题封面）` 参考模板 |
| 3个并列要点 | `grid-3-cards（三卡并列）` 参考模板 |
| 2区不同类型内容 | `grid-2-split（双栏分区）` 参考模板 |
| 流程总览 / 多阶段总览 | `process-overview（流程总览）` 参考模板 |
| 流程步骤 + 全局导图 | `timeline-sidebar（时间线+侧栏导图）` 参考模板 |
| 纯流程步骤 | `timeline-full（全宽时间线）` 参考模板 |
| 痛点 vs 解法对比 | `pain-solution（痛点-解法对照）` 参考模板 |
| 指标公式 / KPI体系 | `kpi-metrics（指标公式）` 参考模板 |
| 多阶段排期 / 权责 | `schedule-horizontal（横向排期）` 参考模板 |
| 角色矩阵 / 角色职责表 | `role-matrix-expanded（角色职责展开）` 参考模板 |
| **以上都不匹配** | **自由设计** — 充分利用 `.glass-panel`、`.data-box`、`.node-timeline`、Mermaid 等设计系统积木块，自行组合 |

> 💡 **判断标准**：问自己「把内容塞进现有模板，会不会让它变形或显得奇怪？」如果是，宁可自创，也别为了套模板而牺牲信息表达。

After outputting the table, ask:
> 以上分页计划是否符合预期？有需要调整的页面顺序、合并、拆分、或内容侧重吗？确认后我会继续输出逐页蓝图确认。

**Wait for user confirmation before proceeding.**
If the user says `继续` or `开始生成` before this confirmation exists, treat that as a request to continue the checkpoint flow, **not** as permission to skip it.

---

## Phase 1B: Blueprint Review（强制确认）

After the user confirms the slide plan, do **not** generate HTML immediately.
First produce a page-by-page **Blueprint Review** in the conversation and wait for one more confirmation.

This checkpoint exists to make the page's information architecture explicit before any visual code is written.
It is where you decide:
- which information must stay directly visible
- which supporting depth belongs in hover / accordion
- which supporting depth should stay visible instead of hiding
- whether a diagram is needed, and if so what role it plays
- whether the page should split rather than over-pack or over-hide

### Blueprint Review Output Rules

1. **Every slide must appear.** Do not only show high-risk pages.
2. **Every slide must include a wireframe first.** The wireframe is a low-fidelity ASCII sketch of the page structure.
3. **The wireframe must look like a page skeleton, not a tag inventory.** Do not output a few bracketed labels on blank lines and call that a wireframe.
4. **Then explain the page.** After the wireframe, provide the page's information plan.
5. **Do not over-compress the content plan.** If a page contains multiple regions, cards, or steps, do not collapse `明面信息（Visible）` or `折叠信息（Hover）` into one sentence. List the concrete visible units and depth units.
6. **All review content must be in Chinese.** If an English term is necessary, add it in parentheses after the Chinese.
7. **Layout names must use the bilingual style** `布局代号（中文名）`.
8. **Do not ask the user to edit a markdown file.** The review happens directly in the conversation.
9. **End with a “风险提醒” section** telling the user which pages deserve the closest attention before generation.

### Required Per-Slide Blueprint Format

Use this exact order for each slide:

1. `第 NN 页 标题`
2. ASCII wireframe
3. `页面判断（Thesis）`
4. `明面信息（Visible）`
5. `折叠信息（Hover）`
6. `图形化表达（Visual）`
7. `布局类型（Layout）`
8. `折叠判断`

If a page has no hover depth, still include:

`折叠信息（Hover）：无`

and explain in `折叠判断` why no hidden depth is needed.

### What the Wireframe Should Show

The wireframe should help the user understand the page's **structure**, not mimic final styling.
Every page's wireframe should make it obvious:
- whether the page is one-column / two-column / three-column
- where the main cards or timelines sit
- where diagrams sit
- which blocks carry hover depth
- where the bottom conclusion or summary line sits, if present

A valid wireframe should usually include obvious ASCII structure such as:
- box edges (`+`, `-`, `|`)
- visibly separated columns
- explicit top / side / bottom zones

Do **not** degrade the wireframe into:
- a loose stack of labels such as `[ 标题 ] [ 内容 ] [ 结论 ]`
- a tag cloud that does not reveal reading order or proportions
- a one-block text list that hides whether the page is split, stacked, or diagram-led

If the page is two-column or three-column, the wireframe must visibly show those columns.
If the page has a right-side locator, bottom summary strip, top ribbon, or side annotation rail, the wireframe must show that zone explicitly.

Keep the wireframe readable and compact. Good enough to reveal structure; no need for pixel realism.

### Blueprint Semantics

The blueprint is not just a layout preview. It is a per-page information assignment pass.

For each slide, explicitly decide:
- what the page's main conclusion is
- what each visible information unit is
- whether each unit has second-layer supporting depth
- whether that second layer should be visible, hover-expandable, diagrammed, or moved to another page

The content plan must preserve enough detail for the user to judge the page before HTML generation:
- `页面判断（Thesis）` should usually be one decisive sentence
- `明面信息（Visible）` should name the concrete cards / sections / steps / bottom summary that stay on the page
- `折叠信息（Hover）` should name the concrete second-layer units, not just say "补充说明"
- if a page has multiple panels, list the units panel by panel instead of compressing them into one blended sentence

If a source unit contains meaningful supporting detail and you choose not to put it in hover, that is acceptable only if:
- the detail remains directly visible, or
- the page is intentionally split and the detail appears on the continuation page

It is **not** acceptable for that detail to silently disappear.

### Blueprint Review Closing Prompt

After listing all slides, always provide:

- `风险提醒`
- a short note on which 3-6 slides the user should inspect most carefully and why
- a concise prompt such as:

> 以上蓝图是否符合预期？你可以直接回复某一页的修改意见，例如“第 07 页：每一步都保留关键产出作为折叠信息”或“第 16 页：右侧不要图，改成四个结构块”。确认后我再开始生成 HTML。

**Wait for user confirmation before generating HTML.**
If the user says `开始生成` but Blueprint Review has not yet been confirmed, return to this checkpoint instead of jumping straight to HTML.

---

## Phase 2: Generate Slide Content & Build HTML

After the user confirms the Blueprint Review (or requests blueprint adjustments), you must generate the slide contents and use the included build script to assemble the final HTML. **Do not output the full HTML containing CSS and JavaScript**, otherwise you will exceed the token limit!

### Pre-Generation Checklist

- [ ] For each source section, explicitly separate `Headline layer / Visible body layer / Reference depth layer`
- [ ] For each slide, pick template from `layout-patterns.md`
- [ ] For any multi-slide sequence, define a page family and keep the family visually consistent
- [ ] Complete the Blueprint Review for every slide and get explicit user confirmation before writing HTML
- [ ] If the user requested generation before confirmations existed, treat that as “continue the workflow” and finish the missing checkpoints first
- [ ] For every slide, decide whether each secondary information unit belongs in `visible / hover / visual / split`
- [ ] Apply best practices from `best-practices.md` especially: overflow guard, heading/body ratio, hover preview setup, Mermaid containment
- [ ] For every slide, first define a stable rectangular main content frame under the title; that frame may be adaptive in height and vertically centered
- [ ] Inside that frame, choose an alignment mode deliberately:
      `content-adaptive` as the default outer-frame strategy,
      use the tallest peer column / card as the alignment ruler so parallel regions share one rectangular footprint,
      reserve `content-fill` for inner regions that need to consume already-determined space,
      and use card-level centering only for sparse cards after the outer frame is already stable
- [ ] For every slide, run a metadata-sanitization check: no internal drafting markers such as `领导更新版` / `修订版` / `终稿` / `v2` appear in visible slide copy unless the user explicitly asked for them
- [ ] For every slide, run an icon pass: decide whether the page needs a title icon, badge icon, card icon, or intentionally no icon; do not leave icon usage to chance
- [ ] For every slide, run a theme-safety check: no visible copy depends on inline fixed colors such as `color:white`, `#fff`, `#ffffff`, `#03111D`, or other raw text-color literals that would break built-in theme switching
- [ ] For every slide containing Mermaid, explicitly check two failure modes before delivery: `diagram extends below viewport` and `large blank canvas remains below/around columns`; if either occurs, revise layout rather than shipping
- [ ] For every slide containing Mermaid, assign a diagram role: `mini-map`, `primary flow`, `relationship map`, or `supporting diagram`
- [ ] For a rich deck, run one explicit diagram-candidate pass: ensure process / evolution / organization / comparison candidates were at least evaluated rather than ignored by default
- [ ] For every slide, run a semantic granularity check: no distinct named phase / role / category should be merged away if there is room to show it
- [ ] For every slide, run a whitespace check: if a major panel or column still has obvious spare space, expand visible text or re-split the content before relying on hover-only detail
- [ ] For every slide, run a content-visibility check: definitions, key conclusions, decision criteria, and causal chains are visible on first screen rather than hidden in `.card-extra` / `.node-extra`
- [ ] For every slide, ensure any meaningful second-layer information is either visible, carried into hover, or intentionally split to another page rather than silently dropped
- [ ] For every slide derived from a table, run a column-preservation check: each source column with analytical value is represented somewhere visible on the slide deck
- [ ] For every slide with both text and Mermaid, run a consistency check: the diagram and visible copy describe the same number of phases / categories / actors
- [ ] For every continuation slide, run a title check: numbering and labeling are presentation-natural (`续` / next page number), never hybrid or confusing
- [ ] For every card/grid template, run an information-budget check: the template has enough visible layers to feel complete, but not so much that it turns back into pasted document prose

### Content Fidelity Rules

- **NEVER drop a sentence** from the source document that has factual or argumentative value
- **Do not distort the source wording or invent new terms.** Preserve the source's key wording, but you may compress long prose into faithful presentation-ready sentences when that helps the visible layer read like a slide rather than a document screenshot.
- **Never delete a named item or analytical dimension.** If the source lists N sub-points, stages, risks, roles, or table rows, the deck must preserve those N units somewhere visible in the deck.
- **NEVER coarsen explicit semantic lists.** If the source text names 5 stages, 3 layers, 6 risks, 4 indicators, or 2 team types with distinct descriptions, the visible layout must preserve that granularity unless the content is split across continuation slides.
- **Preserve exact numbers**: percentages, day-counts, metrics, dates
- **Preserve names**: product names, person roles, phase names, tool names
- **Preserve argumentative structure.** If the source section follows a pattern like `judgment -> why -> implication`, `definition -> explanation`, or `conclusion -> path -> recommendation`, keep that chain intelligible in the visible slide content. Do not reduce it to only the first sentence plus hidden detail.
- **Preserve table semantics, not just table topics.** If a source table contains multiple meaning-bearing columns, the slide deck must carry forward each column's intent. Example: `角色 | 核心定位 | 在 SDD 流程中的主要职责` cannot become only `角色 + 一句定位`; the responsibilities column must remain visibly represented.
- **Visible explanation text should stay presentation-ready.** The visible layer should usually read as a structured summary with 2-4 speaker-friendly points, not as a pasted source paragraph. Use hover depth for supportive wording, not for the page's decisive logic.
- **Visible explanation text should stay visible whenever the slide can afford it**: Only convert a paragraph into a hover preview (`.compact-preview`) when the card or slide is genuinely crowded. If there is obvious spare vertical space, keep the full paragraph visible and rebalance the composition instead. Use `.no-compact` to opt out explicitly.
- **Do not hide the slide's decisive sentence.** If removing a hidden block would materially weaken the page's conclusion, definition, or recommendation, that block should not be hover-only.
- **Prefer semantic summarization over document clipping.** If the source paragraph is long but its role on the slide is to define or frame, extract a faithful visible summary first, then place the longer original wording in `card-extra` or `node-extra`.
- Body text in `<p class="text-muted editable">` — keep sentences complete
- Header text in `<h3 class="editable">` / `<h4 class="editable">` — concise label only, and always visually stronger than body copy
- Do **not** put fixed visible text colors into slide markup. Avoid inline text-color declarations such as `style="color:white"` or `style="color:#fff"` on headings, labels, badges, summary lines, timeline node titles, or card text. Use semantic classes and design-system tokens instead.
- If you need emphasis, prefer semantic classes such as `.text-accent`, `.text-gold`, `.text-muted`, `.solid-tag`, `.role-badge`, accent panel variants, or theme-aware CSS variables. Do not solve emphasis by hardcoding literal text colors in content HTML.

### 1. Generate Slide HTML in Batches (TOKEN LIMIT PREVENTION)

⚠️ **CRITICAL: Never write all slides in a single file-write operation.** Doing so may exceed output limits and fail. Instead, write slides in batches of **3–4 slides maximum** per operation, saving to numbered part files:

```
/tmp/slides_part1.html   ← slides 1–4
/tmp/slides_part2.html   ← slides 5–8
/tmp/slides_part3.html   ← slides 9–N
```

After all parts are written, concatenate them into the final partial file using the available shell command tool:

```bash
cat /tmp/slides_part1.html /tmp/slides_part2.html /tmp/slides_part3.html > /tmp/slides_partial.html
```

**Batch writing workflow:**
1. Use the available file-writing mechanism to create `/tmp/slides_part1.html` (slides 1–4)
2. Use the available file-writing mechanism to create `/tmp/slides_part2.html` (slides 5–8)
3. Use the available file-writing mechanism to create `/tmp/slides_part3.html` (slides 9–N)
4. Use the shell tool to `cat ... > /tmp/slides_partial.html`
5. Use the shell tool to run `python3 build.py ...`

### 1b. Slide Structure Template

Generate a single file containing ONLY the `<section class="slide">` blocks for all slides.
Save this to a temporary file using the available file-writing mechanism (e.g., `/tmp/slides_partial.html`).

**Slide Structure Template:**
Every slide follows this skeleton (do NOT include `<html>`, `<head>`, or `<body>`):

```html
<!-- === SLIDE N: TOPIC === -->
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <!-- slide content here, using layout from layout-patterns.md -->
    </div>
</section>
```

### Mermaid Rules (Use Intentionally, Not Reflexively)

- **Think structurally, not decoratively:** Use Mermaid when it clarifies process, relationships, or hierarchy better than text. Do not add a diagram merely because a source section is structured.
- Always write `<pre class="mermaid">` — Mermaid.js will render it on load
- Do NOT pre-render SVGs into the HTML (browser will render from source text)
- Max 6 nodes per slide diagram. Compress lower-priority nodes into a `Z[...]` placeholder
- In a narrow side column, do **not** stack more than 4-5 vertically connected Mermaid nodes with long labels; switch to a more compact graph, split the slide, or redesign the page
- On dense continuation pages with 5+ visible steps or long step labels, do **not** use a tall full-height right-side mini-map. Switch to `timeline-full`, a compact top locator, or a simpler 3-4 node orientation aid.
- Prefer Mermaid `themeVariables` and theme-aware defaults over inline node text colors.
- Avoid fixed node text colors such as `color:#fff` or `color:#03111D` inside Mermaid source unless the user explicitly wants a non-switchable branded diagram.
- If a specific Mermaid node truly needs emphasis, keep the emphasis semantic and minimal. Do not turn the graph into a set of hardcoded brand swatches that ignore runtime theme switching.

### Diagram Role Rules (New)

Before adding a Mermaid block, decide its role:

- **`mini-map`**: a compact side diagram used to orient the reader within a larger process family; use on continuation process pages
- **`primary flow`**: the main visual object of the page; use when the process itself is the point of the slide
- **`relationship map`**: organization / responsibility / interaction structure; use when the page explains who connects to whom
- **`supporting diagram`**: a smaller explanatory chart that supports a page whose main content is text

Rules:
- Do not put a `primary flow` into a narrow side column.
- Do not use a `mini-map` as the only representation of a complex process if the visible text already lists the full steps.
- Process-page families should keep a stable diagram role across continuation slides.
- If the diagram is visually subordinate to the text, it is `supporting diagram`; shrink and simplify it intentionally instead of pretending it is a hero visual.
- If a page reads clearly without a diagram and the diagram would only duplicate the visible copy, skip the diagram.
- A dense process continuation page may keep the same **orientation role** without keeping the same **layout signature**. Example: `总览页 = process-overview + primary flow`, continuation pages = `timeline-full + compact locator`.

### Slide Numbering Header Convention

```html
<h2 class="slide-title reveal editable" style="font-size: var(--h2-size); margin-bottom: var(--content-gap);">
    <i data-lucide="ICON_NAME" style="color:var(--accent-blue);"></i>
    NN. 标题文字 <span class="text-muted title-meta" style="font-size: 0.6em; vertical-align: middle;">[ 短标签 ]</span>
</h2>
```

Title rule:
- `[...]` 里的补充说明默认只放短标签，尽量控制在 `8-10` 个汉字内，例如 `团队级工作流`、`先分型，再设计机制`
- 如果补充说明已经接近一句话，不要继续塞进标题里；改放到标题下方的 summary / data-box 里
- 页标题默认以单行为优先目标，运行时会做轻微自动缩放；不要依赖它去容纳过长副标题

### 2. Full Assembly & Save

After writing the partial to `/tmp/slides_partial.html`, use the available shell command tool to execute the build script bundled with this skill:

```bash
python3 <skill_dir>/scripts/build.py \
  --content /tmp/slides_partial.html \
  --title "项目名_方案演示" \
  --output "/path/to/save/项目名_方案演示.html"
```
*(Replace `<skill_dir>` with the absolute path to this skill directory, and set the output to the same directory as the source document).*

### 2b. Validate Before Delivery

Before opening the final file, run the lightweight validator bundled with this skill:

```bash
python3 <skill_dir>/scripts/quick_validate.py --skill-dir <skill_dir>
```

This validator is a regression safety net for the highest-risk skill issues:
- stale template examples that still encourage hover-first behavior
- stale workflow instructions that mention non-existent tool names
- missing semantic checks in `SKILL.md`
- missing eval coverage for semantic-granularity regressions

Then lint the generated deck itself:

```bash
python3 <skill_dir>/scripts/lint_slides.py --html "/path/to/save/项目名_方案演示.html"
```

This result-level linter is the last gate before delivery. It is designed to catch the most damaging semantic regressions in generated decks, including:
- merged numbered ranges such as `5.3-5.6`
- hybrid continuation numbering like `10(B)-11`
- text/Mermaid granularity mismatches
- core conclusions hidden inside hover-only blocks
- role/responsibility slides that hide workflow duties in hover content
- slides that look visually under-filled because too much meaningful text lives in hover-only blocks

If a slide is intentionally minimalist, you may opt it out of density warnings in one of two ways:
- use the bundled config in `lint_config.json` for broad title-pattern exemptions such as cover / section-divider pages
- add an explicit HTML comment inside that slide such as `<!-- LINT: minimal-density-ok -->`, `<!-- LINT: cover-slide -->`, or `<!-- LINT: center-focus -->`

Use these exemptions sparingly. They only justify intentional visual minimalism, not hidden core content.

If either validator fails, fix the skill inputs or slide content before relying on the generated result.

---

## Phase 3: Delivery

1. Open the file in browser: `open [filename].html`
2. Tell the user:
   - 文件路径
   - 幻灯片数量、各布局类型
   - 操作说明：`↑↓←→` / `Space` 翻页，`E` 编辑模式，`F` 全屏，`ESC` 退出全屏
   - 编辑提示：hover 左上角或按 `E` 进入编辑，完成后再按 `E` 弹出保存对话框（首次选文件，后续静默覆盖）

---

## Phase 4: Evolution Review

After delivery, do **one short self-evolution pass** before fully closing the task.

### What to review

Review the generated deck, the lint output, and any user feedback, then answer these three questions:

1. **Template opportunity:** Did this deck require a custom layout pattern that recurred or clearly deserves promotion into `layout-patterns.md`?
2. **Skill rule opportunity:** Did the deck expose a repeated failure mode that should become a stronger rule, lint, or validation check?
3. **User input opportunity:** Did the user reveal a preference or pain point that should shape future generations, such as layout naming, density, hover usage, or presentation pacing?

### Required behavior

- This phase must be **user-visible**. Do not treat it as an internal note or silent reflection.
- After delivery, explicitly tell the user that you noticed 1-3 candidate improvements that could be remembered by the skill next time.
- Present those candidates as short numbered items in plain Chinese.
- Then ask the user two direct questions:
  1. `你是否需要我把这些经验沉淀到 skill 里？`
  2. `你是否还有其他希望我记住的偏好或经验？`
- If the answer to any question is **yes**, summarize the candidate improvement for the user first.
- **Do not** add a new template, tighten a generation rule, loosen a lint heuristic, or otherwise evolve the skill without explicit user confirmation.
- Use this phase to surface candidates, evidence, and a recommendation. Treat the user as the approver for skill evolution changes.
- If the improvement is higher-risk or needs repeated evidence, record it as a candidate rather than forcing it into the skill immediately.
- Keep this phase short and practical. The goal is to evolve the skill, not to produce a long retrospective.

### Recommended user-facing format

Use a concise closing block like:

```markdown
这次运行后，我观察到下面 3 点可以作为经验沉淀到 skill 里：

1. xxx
2. xxx
3. xxx

你是否需要我把这些经验沉淀到 skill 里？
你是否还有其他希望我记住的偏好或经验？
```

The examples above are a pattern, not fixed wording. Keep the tone practical and collaborative.

### Suggested command

Run the evolution helper after linting:

```bash
python3 <skill_dir>/scripts/evolution_review.py --html "/path/to/save/项目名_方案演示.html"
```

Use its output as a structured prompt for deciding whether to:
- add a new named template
- tighten an existing rule
- refine lint heuristics
- ask the user one or two focused follow-up questions that improve the skill's future behavior

Important: those actions are **proposals** until the user confirms them.

### User feedback collection

If you ask the user for follow-up input, keep it concrete and minimal. Good examples:
- “这次最影响你观感的是布局空白、信息折叠，还是图文不一致？”
- “你更希望分页计划里的布局名偏业务化，还是偏视觉结构化？”
- “这类流程页你更偏好分步骤展开，还是总览图先行？”

Do not ask broad questions like “你觉得怎么样”. Ask only when the answer can directly improve the skill.

---

## Supporting Files

| 文件 | 用途 | 何时读取 |
|------|------|---------|
| `design-system.md` | 固定设计系统：CSS 变量、组件样式等（供排版参考，实际生成时已由脚本处理） | Phase 0 |
| `layout-patterns.md` | 8 种布局类型的 HTML 结构模板 | Phase 1 & 2 |
| `best-practices.md` | 排版、溢出、交互最佳实践 | Phase 0 & 2 |
| `assets/template.html` | 运行时 HTML 壳子（单一真相源） | Phase 0 |
| `assets/styles.css` | 运行时样式（单一真相源） | Phase 0 |
| `assets/themes.json` | 运行时主题配置（单一真相源） | Phase 0 |
| `assets/runtime/*.js` | 运行时交互逻辑模块（单一真相源） | Phase 0 |
| `lint_config.json` | 结果级 lint 的豁免与模式配置 | Phase 0 / 2 |
| `scripts/build.py` | 组装渲染最终 HTML 文件的脚手架脚本 | Phase 2 |
| `scripts/quick_validate.py` | 技能回归检查脚本 | Phase 2 |
| `scripts/lint_slides.py` | 生成结果语义检查脚本 | Phase 2 |
| `scripts/evolution_review.py` | 生成后的模板/规则/反馈复盘脚本 | Phase 4 |
