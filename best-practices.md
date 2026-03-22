# Best Practices

Rules for generating high-quality ToB presentation slides. Follow these in every generation.

---

## 1. Content Fidelity (Most Important)

**Do not confuse document fidelity with presentation fidelity.**
The deck should preserve the source's meaning, logic, numbers, names, and analytical structure, while still reading like a presentation.

**Never delete information with factual or argumentative value.**
**Never invent new terminology or distort the source's meaning.**
**Never merge or arbitrarily group explicit source items into fewer visible items.**

The user's source document contains carefully chosen wording. When content feels "too long":
- First ask whether the current layout is too coarse. If so, redesign or split the slide before hiding meaning-bearing text.
- Put the summary as the visible `<p class="text-muted">` line only when that summary still preserves the source's argumentative direction.
- Put the full detail in `<div class="card-extra">` or `<div class="node-extra">` only when that detail is supportive rather than decisive.
- If the visible summary would become semantically incomplete, split into two slides (`NN. 标题（续）` or the next normal page number) instead of hiding the rest.

### Source Metadata Sanitization (Critical)

Not every string that appears in the source file deserves to appear in the presentation.

Treat the following as **internal drafting metadata by default**, not audience-facing slide content:
- file-name fragments
- folder-name fragments
- workflow markers such as `领导更新版`、`修订版`、`终稿`、`最新版`、`内部讨论稿`
- version labels such as `v2`、`v3`
- review-state labels such as `for review`、`待确认`

Rules:
- Do not place these markers into any visible slide copy unless the user explicitly asks for them.
- Do not infer a visible title, subtitle, tag, summary line, or body label from the source filename if that wording would expose an internal revision state.
- Business-facing context is acceptable anywhere in the deck: client name, project name, report theme, meeting occasion, or one-line positioning.
- Internal document-management language is not acceptable anywhere in visible slide copy by default, even if it appears in the source filename or folder name.

Good audience-facing metadata examples:
- `神州信息`
- `AI 产研转型方案`
- `管理层汇报`
- `组织能力重构路线`

Bad internal metadata examples:
- `领导更新版`
- `内部讨论稿`
- `修订版 v3`
- `最终汇报版`

### Presentation Layering Protocol (Critical)

Every slide should be built from three layers:

1. **Headline layer**: the visible framing sentence or judgment
2. **Visible body layer**: the speaker-friendly points, steps, or dimensions
3. **Reference depth layer**: the fuller original wording or supporting detail

This skill is not a document paginator. It is a presentation generator.
If a card looks like a pasted paragraph from the source doc, the layering step was skipped.

### Page Blueprint Discipline (Critical)

Before generating HTML, every slide should already have a clear page blueprint in your head:

- what the page's thesis is
- what the visible information units are
- what the second-layer supporting information is
- whether that second layer belongs in hover, stays visible, becomes a diagram, or moves to a continuation slide

The important thing is not “use hover more often”.
The important thing is: **do not let second-layer information disappear silently**.

The Blueprint Review shown to the user should also stay structurally legible:
- The ASCII wireframe should read like a page skeleton, not a tag inventory.
- Prefer visible box edges, explicit columns, stacked regions, sidebars, and bottom summary strips over loose placeholder labels.
- If the page is split into columns or contains a locator / summary / diagram zone, the wireframe should show that split explicitly.
- The content plan beneath the wireframe should name the real visible units and depth units, not compress the whole page into one blended sentence.

If the source contains a meaningful supporting layer such as:
- 关键产出或控制点
- 具体体现 / 对转型的启示
- 角色定位 / 流程职责
- 原因 / 后果

then that layer must be deliberately assigned somewhere:
- visible
- hover (`card-extra` / `node-extra`)
- split to another slide

“Not shown because the page still looked okay” is not an acceptable outcome.

### Semantic Granularity Rules (Critical)

Whitespace is **not** permission to merge content. Before laying out a slide, inspect the source for explicit semantic units and preserve them visibly.

- If the source names `N` phases / team types / principles / indicator dimensions / risk categories, the slide must expose those same `N` units as visible structure unless split across continuation slides.
- Do **not** merge explicit items into a broader bucket just because the template looks cleaner. Example: `知识准备 / 规划分析 / 方案设计 / 开发实施 / 测试验证 / 代码评审与闭环` must remain 6 visible stages, not 3 summarized groups.
- Do **not** turn a two-item contrast into two huge empty cards. If each side only has 2-3 short points, use denser internal composition: stacked `data-box` blocks, inline comparison rows, or a custom split layout that keeps text visible and vertically balanced.
- If a slide still has obvious spare vertical space after the first draft, that is a signal to **show more of the source text**, restore collapsed copy, enlarge the primary diagram, or split the semantics more finely.

### Visibility Hierarchy Rules (Critical)

Some content is too important to hide by default. Keep the following visible whenever possible:

- The sentence that defines the page topic.
- The sentence that states the page's conclusion or recommendation.
- The middle of a causal chain if omitting it breaks the logic from cause to implication.
- The method path in a closing or strategy page, not just the headline judgment.
- The responsibilities column of role/responsibility tables, not just role names or one-line positioning.
- The “启示 / 意义 / why it matters” column of analytical tables when it carries the page's decision value.

If one of these would only be available on hover, assume the slide is under-designed and revise the layout or split the page.

### Source Structure Mapping Rules

Before choosing a layout, classify the source block:

- **Narrative argument:** preserve `claim -> evidence -> implication` visibly.
- **Definition block:** preserve `term -> definition -> why it matters` visibly.
- **Process block:** preserve each numbered step visibly and keep names consistent across text and diagram.
- **Judgment + branches block:** if the source says `overall judgment -> wrong choice A / wrong choice B`, keep the overall judgment visible as the framing line, not only the two branch items.
- **Comparison table:** preserve both the compared entities and the compared dimensions.
- **Role matrix:** preserve both role identity and role-specific responsibilities in the workflow.
- **Insight table:** preserve both factual description and takeaway / implication.

Do not flatten a structured source block into a topic label plus hover detail.

### Page Family Rules

Some slides should not be designed one-by-one. They belong to a **page family** and should share the same layout language.

- Multi-page process sections should keep the same left/right relationship across continuation slides.
- Multi-page highlight / value sections should keep the same card structure, internal layers, and bottom summary treatment.
- Multi-page comparison sections should keep the same comparison axes and internal rhythm.
- If one page in a family uses a right-side mini-map, the continuation pages should normally keep a right-side mini-map too.

Break family consistency only when the information structure truly changes.

### Cross-Representation Consistency

If a slide uses more than one representation of the same source content, they must agree:

- A Mermaid flow and the visible text must show the same stages or categories.
- A summary box must not imply a different grouping from the detailed timeline beside it.
- A section title like `测试验证阶段` must not be followed by a visible block that merges several separately numbered testing steps unless the page is explicitly marked as a continuation and each step still appears somewhere visible nearby.

When in doubt, trust the source structure first and redesign the slide.

### Diagram Role Rules

Do not treat Mermaid as a generic enhancement. Assign a role first:

- **Mini-map**: a side guide for a continuing sequence of steps
- **Primary flow**: the main diagram of the page
- **Relationship map**: a structure / org / actor relationship diagram
- **Supporting diagram**: a smaller clarifying visual that supports text-led content

Implications:
- A narrow right column should normally contain a `mini-map` or `supporting diagram`, not a large primary flow.
- A page family should keep a stable diagram role across its continuation slides.
- If the diagram is only there to orient the reader, simplify it aggressively instead of filling it with every detail.

### Iconography Rules

Lucide icons are part of the design language and should be used intentionally.

Rules:
- A deck should not accidentally become icon-less just because the content is dense.
- Cover slides should usually have at least one meaningful icon in the tag area, title, or both.
- Most content slides should usually have a title icon, a badge icon, or card-level icons when that improves scanning.
- Use icons to strengthen hierarchy and recognition, not as decoration spam.
- If a page intentionally has no icon, that should be a design choice, not an omission.

Good icon placements:
- slide title lead icon
- cover tag icon
- number badge icon
- card title icon for 3-card principle / value slides

Avoid:
- random icon mixing without semantic meaning
- putting a different icon on every bullet
- removing icons from all early slides so the deck loses the established visual language

### Theme-Safe Output Rules (Critical)

This skill's runtime supports multiple built-in themes. Therefore, generated slide markup must stay **theme-switchable**.

Rules:
- Do **not** hardcode visible text colors in generated slide HTML.
- Do **not** use inline text-color declarations such as `style="color:white"`、`style="color:#fff"`、`style="color:#ffffff"`、`style="color:#03111D"` on headings, labels, badges, summary lines, node titles, or body text.
- Do **not** solve readability by forcing fixed white text onto dark cards or fixed dark text onto light cards. Let the runtime theme tokens control foreground contrast.
- Use semantic classes and design-system tokens instead:
  - `.text-accent`
  - `.text-gold`
  - `.text-muted`
  - accent panel variants
  - badge/tag components
  - CSS variables already defined in the runtime shell
- If a sentence must visually read stronger, change hierarchy or component treatment first. Do not jump straight to hardcoded text color.

Good:
```html
<h4 class="editable">核心任务</h4>
<p class="dense-text text-muted editable">围绕用户需求持续迭代。</p>
```

Bad:
```html
<h4 class="editable" style="color:white;">核心任务</h4>
<p class="editable" style="color:#fff;">围绕用户需求持续迭代。</p>
```

### Theme-Safe Mermaid Rules

Mermaid diagrams must also remain compatible with runtime theme switching.

Rules:
- Prefer runtime `themeVariables` to determine node text color and general contrast.
- Avoid inline Mermaid styles that force text colors such as `color:#fff` or `color:#03111D`.
- Only add per-node inline Mermaid styling when the node needs true semantic emphasis, and keep that styling minimal.
- If the diagram can read clearly with default runtime theming, do not add custom node colors at all.

Good:
```mermaid
graph TD
    A["知识准备"] --> B["规划分析"]
    B --> C["方案设计"]
```

Risky / usually avoid:
```mermaid
graph TD
    A["知识准备"] --> B["规划分析"]
    style A fill:#FF7D00,stroke:#FF7D00,color:#fff
```

### Continuation Slide Naming

Continuation slides should read naturally in a live presentation.

- Good: `11. 测试验证阶段（续）`
- Good: `11A. 测试验证阶段`
- Good: split into the next normal page number if the narrative reads better
- Avoid mixed labels like `10(B)-11`, which expose generation mechanics instead of presentation logic

Preserve exactly:
- All percentages and numeric targets (`30%`, `74人天`)
- All product/tool names (`InfCode`, `DeepWiki`, `.mdc`, `Spring Boot`)
- All role/org designations
- All conditional qualifiers ("须"、"建议"、"当且仅当")
- All dates and milestones

---

## 2. Typography Standards

**Forbidden:**
- Emoji as list decorators (`✅`, `⚡`, `🔥`) — breaks ToB professionalism
- Plain `<ul><li>` with browser default bullets — always use `<ul class="custom-list">`
- Raw monospace numbers like `1.` `2.` `3.` — use `[ 01 ]` badge format or `<span class="node-num">`
- System fonts — must load Space Grotesk from Fontshare

**Required:**
- All typography must use `clamp()` via CSS variables (never hardcoded px)
- `<strong>` text on dark backgrounds needs color/glow: use `.hl-blue`, `.hl-gold`, `.hl-green` classes
- Section headers: `[ 01 ]` prefix style for sub-items within a data-box
- Code/tool references: wrap in `<code class="inline-code">text</code>`

**Hard rule:** `h4` in cards/timelines must be visually larger than adjacent `.dense-text`. If the heading reads smaller than the paragraph below it, the slide is wrong.

**Font scale (exact values from design system):**
```
--title-size:  clamp(2.6rem, 5vw, 4.4rem)
--h2-size:     clamp(2.2rem, 4vw, 3.5rem)
--h3-size:     clamp(1.8rem, 2.8vw, 2.5rem)
--h4-size:     clamp(1.18rem, 1.6vw, 1.52rem)
--body-size:   clamp(1.08rem, 1.45vw, 1.32rem)
--small-size:  clamp(0.88rem, 1vw, 1.02rem)
```

---

## 3. Viewport Overflow Prevention

**Every slide is exactly `100vh`. Content that overflows is silently clipped.**

The overflow chain:
```
.slide (100vh, overflow:hidden)
  → .slide-content (max-height:100%, overflow:hidden)
    → .card / .container (max-height:100%)
      → .glass-panel (overflow:hidden)
        → content
```

Rules:
- NEVER set `max-height` to a pixel value on content containers — use `max-height: 100%`
- When font size increases, simultaneously reduce ALL gap/padding values
- Dense slides: use `gap: 0.8rem` instead of `var(--content-gap)` on node-timelines
- Dense slides: use `padding: 0.45rem 1rem` instead of default on `.node-item`

---

## 3b. Anti-Blank-Space Rules (CRITICAL)

**Large blank areas on a slide look broken and unprofessional.**
But filling vertical space is not the only solution: a stable rectangular content frame may also be shorter than the viewport, as long as it remains balanced and vertically centered.

### Alignment Strategy (Critical)

**The page must first establish a stable rectangular content frame.**
That frame sits under the title and defines the visual outer boundary of the slide's main body.
In a parallel layout, the tallest peer element defines the frame height; the other peer elements align to that height so the page reads as one rectangle.
Only **inside** that frame should inner fill behavior happen.

This means:
- The top-level `grid-2`, `grid-3`, or top-level custom grid should preserve a clean rectangle with aligned top and bottom edges.
- Do not let adaptive height on the main layout container create ragged columns, staggered bottoms, or “floating” panels.
- The outer frame itself should usually be shorter than the viewport and vertically centered, while still reading as one stable rectangle.
- If a page needs stronger structure, first align peer elements to the tallest one; do not jump directly to stretching the whole page.
- If a page needs lighter visual density, keep the outer frame stable and make the **internal card content** adaptive or vertically centered.

Choose alignment in this order:

1. **Outer frame rule**: define a rectangular main content frame first.
2. **Inner alignment mode**:
   - **`content-adaptive`**: use as the default outer-frame strategy so the main frame follows content height while preserving a clean rectangular footprint.
   - **peer-height alignment**: in `grid-2` / `grid-3` pages, use the tallest peer element as the ruler and let the other peer elements match it.
   - **`content-fill`**: use only inside a frame whose height is already justified, for example an inner diagram area or an inner panel body that should consume remaining space.
   - **card-level centering**: when a card is still visually sparse after the frame is stable, center the content inside that card instead of collapsing the whole page.

Rule of thumb:
- Start from `content-adaptive` unless you have a concrete reason not to.
- If the page reads like a compact argument, lightweight comparison, short summary, or low-density two-column page, keep the outer frame adaptive and vertically centered.
- Even on workflows, matrices, and navigable structures, first ask whether tallest-peer alignment already solves the frame problem before introducing outer `content-fill`.
- If the page feels empty only because content sits at the top of tall cards, use card-level centering before adding filler copy.
- Do **not** use `content-fill` merely because the page has two columns. A sparse `grid-2 content-fill` page is one of the most common causes of large empty blocks below the content.

Common causes of blank space and how to fix them:

1. **Column imbalance in `grid-2-split`:** First preserve the outer rectangular frame. Start with `content-adaptive`, then let the tallest column define the frame height. Keep `align-items: stretch` so the two columns share one rectangular footprint. Do not let one column collapse shorter than the other, and do not upgrade to outer `content-fill` unless there is a specific structural reason.
   ```html
   <div class="grid-2 content-adaptive reveal stagger-1">
       <div style="display:flex;flex-direction:column;gap:var(--element-gap);">
           <div class="glass-panel accent-blue" style="height:100%;"> ... </div>
       </div>
       <div class="glass-panel accent-gold" style="height:100%;"> ... </div>
   </div>
   ```

2. **Mermaid containers too short:** When a diagram is the primary content of a column (e.g., embedded inside a `glass-panel`), set its wrapping container to `flex-grow: 1; min-height: 200px;` so it expands to use all available space. Also set `height: 100%` on the `pre.mermaid` element itself.
   ```html
   <div class="data-box" style="flex-grow:1;min-height:200px;overflow:hidden;">
       <pre class="mermaid" style="background:transparent;margin:0;height:100%;">
       ...
       </pre>
   </div>
   ```

   **Center the diagram inside its box.** Mermaid diagrams should not cling to the top-left corner of a large container. The container should center the SVG horizontally and vertically, and the SVG should scale with `max-width:100%` and `max-height:100%` so it is as large as possible without clipping.

   **Choose direction for readability, not habit.**
   - Use `TD` / vertical flow when the diagram is a causal chain, sequential path, or a narrow reading sequence.
   - Use `LR` only when the container is genuinely wide enough and the labels remain large and legible.
   - If a horizontal Mermaid becomes small, sparse, or hard to read, switch it to a vertical structure before shrinking the text.

3. **Sparse card with too little text:** Do NOT shrink the container. Instead, make the diagram or data-box fill the remaining space using `flex-grow: 1`. If still sparse, consider adding a `data-box` with additional context quotes or supplementary info pulled from source text.
   - Before hiding any text, ask whether the spare space should instead be used to show more of the original wording.
   - If the slide remains sparse because multiple source items were merged together, undo the merge and restore one visual unit per source item.
   - If the template still feels empty after restoring meaningful content, that is often a sign the template family is wrong, not that the page needs filler text.

4. **Single-column slide:** Avoid placing a single short panel in a `grid-2`. Use a full-width `glass-panel` with internal `grid-2` or `node-timeline` instead.

5. **Outer grid using the wrong fill strategy:** If you see dotted background showing as a large empty block below both columns on a compact argument / comparison page, the usual problem is that the outer grid was incorrectly set to `content-fill`. Switch back to `content-adaptive` first, then keep the columns equal-height inside that adaptive frame:
   ```html
   <div class="grid-2 content-adaptive reveal stagger-1">
   ```

   If the page is truly a workflow, matrix, or diagram-led structure and tallest-peer alignment still does not create a convincing frame, then limited use of outer `content-fill` may be appropriate:
   ```html
   <div class="grid-2 content-fill reveal stagger-1">
   ```
   In both cases, keep the outer frame rectangular and the two sides aligned to the tallest column. The goal is not “fill the screen”; the goal is “form a stable rectangle and center it”.

**Overflow check (JS):**
```javascript
function isSlideOverflowing(el) {
    let p = el;
    while (p && !p.classList.contains('slide')) p = p.parentElement;
    const content = p?.querySelector('.slide-content');
    return content ? content.scrollHeight > content.clientHeight * 1.02 : false;
}
```
The JS in `boilerplate.md` already uses this to dynamically decide accordion vs. tooltip.

---

## 4. Hover Interactions (Available on Every Slide)

**Two built-in interaction systems exist in the runtime shell:**

### A. Spotlight Dimming (via CSS `:has()`)
Already in `design-system.md`. When user hovers one `.glass-panel`, siblings drop to `opacity: 0.4`.
Same for `.node-timeline:has(.node-item:hover) .node-item:not(:hover)`.

This creates a "stage spotlight" effect — do not remove or disable.

### B. Hover Accordion (Use Sparingly, Avoid Empty-Looking Slides)
**Crucial Aesthetic Rule:** A slide is not a document page. If explanatory copy is long, keep the first screen readable and reveal depth on hover.
- **Normal/Light Content:** If a paragraph fits within about 3 lines, show it in full.
- **Medium/Dense Content:** If a visible paragraph exceeds about 3 lines, clamp it into a hover preview (`.compact-preview`) only when the slide or panel is genuinely crowded.
- **Tall/Airy slides:** If the card or slide still has obvious spare vertical space, do not compact just because the paragraph crosses 3 lines. Keep the full copy visible and rebalance the card vertically instead, for example by using `justify-content:space-between`. You can opt out explicitly with a `.no-compact` parent.
- **Heavy Content:** When there is a clear summary/detail split, put summary in `<p>` or `<h4>` and move the rest into `<div class="node-extra">` or `<div class="card-extra">`.
- **Structured Supporting Layers:** If a step, comparison row, or analysis unit naturally contains a second-layer control point / output / implication, prefer making that explicit in `node-extra` or `card-extra` rather than silently dropping it.
- **Runtime safety net:** The injected JS auto-compacts long direct child paragraphs inside `.node-item` and `.glass-panel` only when the slide is actually dense. If there is obvious spare height, the paragraph should remain fully visible. Do not use tooltip bubbles for these compact previews; if a detail block truly needs an overlay interaction, model it explicitly with `.node-extra` / `.card-extra` instead of relying on paragraph previews.
- Not every slide needs meaningful hidden depth. A complete slide with no hover-only content is acceptable when the visible layer is already strong and balanced.

**Never hide these by default unless the slide is truly overloaded and already split as far as reasonable:**
- core conclusions
- definition bodies
- method paths
- recommendation logic
- numbered steps that carry distinct control points
- table columns that contain the real analytical value

### Template Information Budgets

Templates should have a minimum visible payload:

- `grid-3-cards`: each card should usually contain 2-3 visible layers, not just one statement and one empty box
- `grid-2-split`: each side should carry a distinct content role; if one side is much weaker, redesign instead of stretching
- `timeline-sidebar`: left side is detailed steps, right side is orientation aid; do not make the right side the visual afterthought
- `timeline-sidebar`: best for medium-density continuation pages; if the locator starts creating empty canvas or visual drag, downgrade the locator or switch family
- `role-matrix-expanded`: every role card should show both positioning and workflow responsibility, not just a title

Default alignment guidance:

- `grid-3-cards`: keep the outer three-card frame stable; the whole three-card block may be adaptive in height, while cards remain aligned
- `grid-2-split`: keep the outer two-column frame stable; choose adaptive or fill for the whole block based on page density, but keep the columns aligned
- `timeline-sidebar` / `role-matrix-expanded`: start from `content-adaptive`; only upgrade inner regions that truly need remaining space
- `process-overview`: choose between adaptive and fill based on whether the overview diagram is truly primary, not by template habit

**Do NOT add explicit "hover to expand" or "click here" labels.** The interaction must be implicit.

---

## 5. Mermaid Diagrams (Use by Role, Not by Reflex)

**When to use:** Identify the following scenarios in the source text and consider Mermaid when it improves comprehension more than a text-only treatment:

1. **流程演进 (Process & Flow):** 业务审批流、系统生命周期、用户操作步骤、决策树 (`graph TD` / `flowchart LR`).
2. **结构分解 (Mind Maps & Breakdown):** 枯燥的并列型概念体系分解、核心产品功能特性拆解、需求矩阵 (`graph LR` only — see BANNED types below!).
3. **架构与拓扑 (Architecture & Topology):** 技术架构设计、多维内部模块层级依赖、系统上下游集成关系 (`graph TD`).
4. **协同与时序 (Sequence & Interaction):** 跨部门/跨角色的协作行为时序、系统接口 API 数据流转 (`sequenceDiagram`).
5. **排期与里程碑 (Gantt & Roadmap):** 实施计划、阶段性里程碑、开发任务排期表 (`gantt`).
6. **多维阵列评判 (Quadrant):** 选型优先级矩阵、风险评估、投入产出比波士顿矩阵、SWOT (`quadrantChart`).
7. **角色与组织链 (Org Chart):** 团队组成建设、汇报链条、跨模块职责分工矩阵 (`graph TD`).

### ⛔ BANNED Mermaid Types (Rendering Issues)

| Banned type | Reason | Use instead |
|-------------|--------|-------------|
| `mindmap` | Renders as broken black blocks at runtime in this presentation context | `graph LR` with branch nodes |
| `timeline` | Inconsistent rendering across browser versions | `gantt` or `graph LR` |

**Example: Replace `mindmap` with `graph LR`:**
```
// ❌ WRONG - mindmap causes rendering failures:
mindmap
  root((Core))
    Branch A
    Branch B

// ✅ CORRECT - graph LR renders reliably:
graph LR
root((核心)) --> A[分支A]
root --> B[分支B]
A --> A1[子项1]
A --> A2[子项2]
style root fill:#03111D,stroke:#FF7D00,color:#fff
style A fill:transparent,stroke:#26F2FF,color:#fff
style B fill:transparent,stroke:#26F2FF,color:#fff
```

**Node count limit:** Max 5-6 active nodes per slide. Compress extras:
```
Z[后续步骤 ...] 
style Z fill:transparent,stroke:none,color:#666
```

**Matching the design system:**
- Write raw Mermaid text (`<pre class="mermaid">`) — NOT pre-rendered SVG
- Mermaid.js renders it at runtime using theme config in `boilerplate.md`
- Use inline `style` syntax to give specific nodes colors matching design system

### Mermaid Space & Legibility Rules

**Mermaid text is small. Diagrams need generous space to be readable.**

- **Minimum container height for main diagrams:** `min-height: 220px`. For diagrams in full-column layouts (no competing text), use `min-height: 300px`.
- **Sidebar mini-maps:** use exactly `260px` width with `height: 100%` on the container.
- **Always set `height: 100%` on `pre.mermaid`** so Mermaid's SVG fills the available space:
- **Center Mermaid by default**: the `pre.mermaid` wrapper should use flex centering, and the SVG should use `width:auto; height:auto; max-width:100%; max-height:100%`.
  ```html
  <pre class="mermaid" style="background:transparent;margin:0;height:100%;min-height:220px;">
  ```
- **Prefer fewer nodes and larger labels** over dense diagrams. A diagram with 4 readable nodes beats 8 cramped ones.

### Diagram Choice Decision

Ask these in order:

1. Is the page's main job to explain a sequence, a relationship, or a topology?
2. Would a diagram clarify that job better than a structured visible summary?
3. Does the selected area have enough room for the diagram role you want?
4. Is the diagram duplicating the visible copy, or adding orientation/value?

If the answer to 2 is "no", skip Mermaid.
If the answer to 3 is "no", redesign the layout or downgrade the diagram role.
- **Rich-deck candidate pass:** On a longer strategy/process deck, explicitly evaluate at least these Mermaid candidates when they exist: overall process/path, evolution ladder, organization/relationship, comparison/positioning. You may still keep some text-only, but not by omission.
- **Narrow side-column rule:** In a right/left side column, do not use a tall top-to-bottom Mermaid with more than about 4-5 long-label nodes. Compress the structure, switch orientation, or split the content across slides.
- **Dense continuation-page rule:** If the left side already contains 5+ visible process steps or long multi-line step labels, do not keep a full-height right sidebar mini-map just for consistency. Prefer `timeline-full` with a compact locator chip / ribbon, or simplify the locator to 3-4 nodes.
- **For diagrams in `grid-2-split` columns:** wrap in a `data-box` that uses `flex-grow:1` to expand into unused column space:
  ```html
  <div class="glass-panel mermaid-stage" style="background:rgba(3,17,29,0.5);flex-grow:1;">
      <div class="data-box" style="margin-top:0.5rem;flex-grow:1;overflow:hidden;min-height:220px;">
          <pre class="mermaid" style="background:transparent;margin:0;height:100%;width:100%;">
      ...
          </pre>
      </div>
  </div>
  ```
- **Never center-shrink diagram parents:** Do not use `align-items:center` on the panel that directly wraps a Mermaid chart, otherwise the container collapses to content width and the chart becomes tiny.
- **Always force diagram width ownership:** The Mermaid wrapper and its `data-box` must both have `width:100%` or use `.mermaid-stage`.
- **For saved/pre-rendered SVGs:** also force `svg { width:100% !important; height:auto !important; }`, otherwise edited HTML files may reopen with undersized diagrams.
- **Delivery gate:** If a Mermaid slide still produces either `bottom clipping` or `obvious empty canvas under the neighboring column`, the layout is not done. Rebuild the slide with a denser visual composition before shipping.

**Containment rules:**
- Always wrap `<pre class="mermaid">` in a size-constrained parent (e.g., `.data-box` with `overflow:hidden`)
- Do NOT set `margin` on the `<pre>` tag — parent padding is sufficient
- For sidebar Mini-Maps, constrain container to `260px` width; Mermaid auto-scales

**Mini-Map cross-slide consistency (timeline-sidebar):**
- Slide N highlights nodes X.1–X.3
- Slide N+1 highlights Y.1–Y.2, and compresses X nodes into a greyed placeholder
- This creates "moving spotlight" navigation feel

---

## 6. Lucide Icons

CDN: `<script src="https://unpkg.com/lucide@latest"></script>`  
Init: Call `lucide.createIcons()` at end of DOMContentLoaded.

Usage: `<i data-lucide="icon-name"></i>` — Lucide replaces with SVG on init.

**Good icons for ToB context:**
| Concept | Icon |
|---------|------|
| Goal / target | `crosshair`, `target` |
| Phase / commit | `git-commit` |
| Speed / efficiency | `zap`, `trending-up` |
| Architecture | `workflow`, `git-branch` |
| Schedule | `calendar` |
| Testing | `shield-check` |
| Terminal / code | `terminal-square` |
| Analytics | `bar-chart-2`, `pie-chart` |
| Cover page | `sparkles` |

**CSS for icon alignment (in design-system.md):**
```css
.lucide { width:1.15em; height:1.15em; vertical-align:-0.15em; display:inline-block; margin-right:0.25em; stroke-width:2.25; }
```

---

## 7. Edit Mode & Save (Always Include)

**Never omit the editor.** It is not optional. See `boilerplate.md` for complete implementation.

Key behaviors:
- Hover top-left corner → `[ EDIT MODE ]` button fades in with 400ms grace period
- Press `E` key → toggle edit mode
- Entering edit mode: all `.editable` elements get `contenteditable="true"`, button turns teal
- Exiting edit mode: saves to localStorage + triggers `saveToFile()` (writes directly to disk)
- `saveToFile()` uses File System Access API + IndexedDB for persistent file handle
- First save: shows file picker with current filename pre-filled
- Subsequent saves: writes silently, no dialog
- Browser feedback: `[ 保存中… ]` → `[ ✅ 已保存 ]` → back to `[ EDIT MODE ]`

---

## 8. Fullscreen (Always Include)

**Never omit the fullscreen button.** See `boilerplate.md` for complete implementation.

- Button: `[ 全屏 ]` in top-right, `opacity: 0.65` so it doesn't distract during presentation
- On enter fullscreen: button becomes `[ 退出全屏 ]` with gold border
- `F` key shortcut to toggle
- `ESC` exits fullscreen natively (browser behavior, no extra code needed)

---

## 9. Color Emotional Coding

Match accent colors to semantic meaning:

| Color | Use when |
|-------|----------|
| `accent-blue` (orange) | General content, primary steps, setup |
| `accent-gold` (cream) | Core milestones, ROI, key deliverables, value |
| `accent-green` (teal) | Completion, quality, verified results, acceptance |
| `accent-pink` (red) | Risks, pain points, challenges, problems |

In timelines: mix colors per phase type, not by position.
E.g., development steps → blue; ROI calculation → gold; sign-off → green.

---

## 10. No Gradients

**CSS gradients are forbidden.** Use solid colors, opacity layers, and SVG dot patterns instead.

The dot-pattern background:
```css
background-image: url("data:image/svg+xml,%3Csvg width='40' height='40' viewBox='0 0 40 40' xmlns='http://www.w3.org/2000/svg'%3E%3Ccircle cx='20' cy='20' r='1' fill='%23FF7D00' fill-opacity='0.15'/%3E%3C/svg%3E");
```
This creates visual richness without gradients.

---

## 11. Keyboard Navigation (Always Include)

All navigation is in `boilerplate.md`. Summary:
- `↑↓←→` / `Space` — flip slides
- `E` — toggle edit mode
- `F` — toggle fullscreen
- `ESC` — exit fullscreen (native browser behavior)

When in edit mode, `Space` should NOT flip slides (it types a space instead).
This is handled in boilerplate: `e.key === ' ' && !window.editor.isActive`.
