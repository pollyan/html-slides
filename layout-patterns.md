# Layout Patterns

8 slide layout **references** — starting points for inspiration, not mandatory templates.

> ✨ **核心原则：内容合理性优先于模板匹配。**
> 
> 先分析每页内容的**信息结构本质**，再决定展现方式。
> 当内容适合某种现有布局时，拿来用；当内容有更好的展现方式时，提倡自由设计。
>
> 如果一组页面属于同一个**页面家族**，先统一家族结构，再逐页填内容，不要每一页都重新发明。
>
> 同时先决定这页的**对齐策略**：
> - 先定义一个**稳定矩形版心**：标题下方的主内容区必须先形成稳定矩形
> - `content-adaptive`：默认的外层版心策略；版心按内容自然高度收缩，并整体上下居中
> - 以**最高并列元素**为尺：其余并列元素向这个高度对齐，共同形成稳定矩形
> - `content-fill`：只在已经合理确定高度的内层区域里使用，用来分配剩余空间
> - `.cards-centered`：卡片本身稀疏时，再在卡片内部做垂直居中

---

## Layout Selection Quick Guide

| 内容结构本质 | 参考布局 |
|---------------------|-------------|
| 封面 / title page | `title-hero（标题封面）` |
| 3 个并列目标 / 原则 / 结果 | `grid-3-cards（三卡并列）` |
| 2 块不同类型的内容区域 | `grid-2-split（双栏分区）` |
| 流程总览 / 多阶段总览 | `process-overview（流程总览）` |
| 流程步骤 + 全局导航图（中等密度） | `timeline-sidebar（时间线+侧栏导图）` |
| 流程步骤（高密度 / 导图不适合） | `timeline-full（全宽时间线）` |
| 痛点 vs 解决方案 | `pain-solution（痛点-解法对照）` |
| KPI / 公式 / 评价标准 | `kpi-metrics（指标公式）` |
| 排期 / 阶段 / 日期 / 角色 | `schedule-horizontal（横向排期）` |
| 角色矩阵 / 角色职责表 | `role-matrix-expanded（角色职责展开）` |
| **以上都不匹配** — 自由发挥 | **见本文末尾「自由布局指引」** |
| 内容太多，一张夹不下 | Split into two slides, use `（续）` / `A页` / next natural page number |

## Page Family First

以下内容不要单页思维处理：

- 连续流程页
- 连续亮点/价值页
- 连续对比页
- 连续角色/职责页

规则：
- 先决定这一组页面共用哪种结构
- 再决定每一页承载哪部分内容
- 同一组页面默认保持相同的图表角色、卡片节奏和左右分布

## Layout Name Map

以后在分页计划里，建议统一用“代号 + 中文名”的写法，方便用户快速理解版式。

| 布局代号 | 中文名 | 直观理解 |
|---------|--------|---------|
| `title-hero` | 标题封面 | 大标题 + 一句定位的封面 / 章节页 |
| `grid-3-cards` | 三卡并列 | 3 个并列观点或阶段卡片 |
| `grid-2-split` | 双栏分区 | 左右两块异质内容并排 |
| `process-overview` | 流程总览 | 完整阶段列表 + 对应总览导图 |
| `timeline-sidebar` | 时间线+侧栏导图 | 左侧步骤，右侧全局流程图 |
| `timeline-full` | 全宽时间线 | 单列纵向步骤展开 |
| `pain-solution` | 痛点-解法对照 | 左痛点、右解法的对照页 |
| `kpi-metrics` | 指标公式 | KPI、公式、评价标准页 |
| `schedule-horizontal` | 横向排期 | 按阶段横向展开排期与权责 |
| `role-matrix-expanded` | 角色职责展开 | 角色定位与流程职责同时可见 |

---

## 1. `title-hero`（标题封面）

**Use for:** Cover slide, closing slide, section divider.

**Cover metadata rule:** the cover may show client name, project name, report theme, meeting occasion, or one-line positioning. Do **not** default to exposing internal drafting markers from the source filename such as `领导更新版`、`修订版`、`终稿`、`v2` unless the user explicitly asks for them.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <!-- LINT: cover-slide -->
        <div class="glass-panel accent-blue reveal" style="min-height: 60vh; justify-content: center;">
            <div style="display: flex; gap: 1rem; margin-bottom: 1.5rem;">
                <span class="solid-tag editable">
                    <i data-lucide="sparkles" style="width:1em;height:1em;margin-right:4px;"></i>
                    客户 / 业务单元
                </span>
                <span class="solid-tag outline editable">汇报场景 / 项目主题</span>
            </div>
            <h1 class="editable" style="font-size: var(--title-size); margin-bottom: 1.5rem;">
                项目主标题<br>
                <i data-lucide="terminal-square" style="color:var(--accent-blue);width:1em;height:1em;"></i>
                <span class="text-accent">副标题强调词</span>
            </h1>
            <div class="data-box" style="border-left-width:6px;border-left-color:var(--accent-blue);max-width:900px;">
                <p class="editable" style="font-size:var(--h3-size);margin-bottom:0.5rem;color:white;font-weight:bold;">一句话定位</p>
                <p class="text-muted editable">背景说明段落，保留原文完整表述。</p>
            </div>
        </div>
    </div>
</section>
```

---

## 2. `grid-3-cards`（三卡并列）

**Use for:** 3 parallel goals / principles. Prefer full visible copy first; hover detail is optional only when the slide is genuinely dense.

**Minimum information budget:** each card should usually contain at least 2 visible semantic layers, and often 3 (`事实层 / 启示层 / 管理含义层` or similar). If you only have a title and one short paragraph, choose a denser layout or enrich the card structure.

**Alignment default:** keep the outer three-card frame stable first. Inside that frame, cards can remain adaptive; if they still feel visually top-heavy, add `.cards-centered`.

**Icon rule:** by default, keep the title lead icon and the card badge icons. Do not silently remove icons from the whole section unless the page has a strong minimalist reason.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <h2 class="slide-title reveal editable" style="font-size:var(--h2-size);margin-bottom:var(--content-gap);">
            <i data-lucide="ICON" class="text-accent"></i>
            NN. 标题 <span class="text-accent">关键词</span>
        </h2>
        <div class="grid-3 content-fill cards-centered reveal stagger-1">
            <div class="glass-panel accent-blue">
                <div style="display:flex;align-items:center;gap:1rem;">
                    <span class="number-badge"><i data-lucide="trending-up" style="margin:0;"></i></span>
                    <h3 class="editable" style="font-size:var(--h3-size);">卡片标题</h3>
                </div>
                <div class="data-box highlight" style="flex-grow:1;">
                    <p class="text-muted editable" style="margin-bottom:0.5rem;">完整可见内容，关键数字 <strong>XX%</strong> 与判断保持原文。</p>
                    <!-- Optional supporting detail only when the slide is truly crowded:
                    <div class="card-extra editable">补充说明（非页面主结论）</div>
                    -->
                </div>
            </div>
            <div class="glass-panel accent-gold">
                <div style="display:flex;align-items:center;gap:1rem;">
                    <span class="number-badge" style="background-color:var(--accent-gold);"><i data-lucide="pie-chart" style="margin:0;color:var(--bg-dark);"></i></span>
                    <h3 class="editable" style="font-size:var(--h3-size);">卡片标题</h3>
                </div>
                <div class="data-box" style="flex-grow:1;">
                    <p class="text-muted editable" style="margin-bottom:0.5rem;">完整可见内容。</p>
                </div>
            </div>
            <div class="glass-panel accent-green">
                <div style="display:flex;align-items:center;gap:1rem;">
                    <span class="number-badge" style="background-color:var(--accent-green);"><i data-lucide="shield-check" style="margin:0;"></i></span>
                    <h3 class="editable" style="font-size:var(--h3-size);">卡片标题</h3>
                </div>
                <div class="data-box" style="flex-grow:1;">
                    <p class="text-muted editable" style="margin-bottom:0.5rem;">完整可见内容。</p>
                </div>
            </div>
        </div>
    </div>
</section>
```

---

## 3. `grid-2-split`（双栏分区）

**Use for:** Two distinct content areas (e.g., scope + measurement rules). Can embed Mermaid in one side.

**Minimum information budget:** both sides must have a clear and different role. If one side becomes a narrow decorative diagram while the other side carries all of the meaning, redesign the page.

**Alignment default:** keep the outer two-column frame stable. Start with `content-adaptive` on the top-level grid and vertically center the outer frame in the slide. Use the tallest peer column as the ruler and align the other peer column to it so the whole page forms one rectangle. Only use `content-fill` inside inner regions that need to consume already-justified space.

**Icon rule:** the slide title should usually keep a lead Lucide icon, especially in early deck pages where the visual language is still being established.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <h2 class="slide-title reveal editable" style="font-size:var(--h2-size);margin-bottom:var(--content-gap);">
            <i data-lucide="crosshair" class="text-accent" style="width:1em;height:1em;"></i>
            NN. 标题
        </h2>
        <div class="grid-2 content-adaptive reveal stagger-1">
            <!-- Left column: multiple stacked panels -->
            <div style="display:flex;flex-direction:column;gap:var(--element-gap);">
                <div class="glass-panel accent-blue">
                    <h3 class="editable" style="font-size:var(--h3-size);">左侧标题</h3>
                    <p class="dense-text text-muted editable">内容摘要。</p>
                    <div class="data-box" style="margin-top:0.5rem;padding:0.8rem;overflow:hidden;">
                        <strong style="color:white;font-size:var(--small-size);display:block;margin-bottom:0.5rem;">架构图：</strong>
                        <pre class="mermaid" style="background:transparent;margin:0;text-align:center;">
graph LR
A[节点A] --> B{网关}
B -->|路径1| C[结果C]
B -->|路径2| D[结果D]
style A fill:transparent,stroke:#26F2FF,stroke-width:2px,color:#fff
style B fill:#03111D,stroke:#FF7D00,color:#fff
style C fill:#1a1a1a,stroke:#666,stroke-dasharray:5 5,color:#aaa
style D fill:transparent,stroke:#00E676,stroke-width:2px,color:#fff
                        </pre>
                    </div>
                </div>
                <div class="glass-panel accent-blue">
                    <h3 class="editable" style="font-size:var(--h3-size);">左侧第二块</h3>
                    <ul class="custom-list text-muted dense-text">
                        <li class="editable"><strong>要点：</strong>详细内容。</li>
                        <li class="editable"><strong>要点：</strong>详细内容。</li>
                    </ul>
                </div>
            </div>
            <!-- Right column -->
            <div class="glass-panel accent-gold" style="justify-content:flex-start;">
                <h3 class="editable" style="font-size:var(--h3-size);margin-bottom:1rem;">右侧标题</h3>
                <div class="data-box" style="margin-bottom:1rem;">
                    <h4 class="editable" style="color:white;margin-bottom:0.5rem;">[ 01 ] 子项</h4>
                    <p class="dense-text text-muted editable" style="margin-bottom:0.5rem;">详细描述，保留数字和量化信息。</p>
                </div>
                <div class="data-box highlight">
                    <h4 class="editable" style="color:white;margin-bottom:0.5rem;">[ 02 ] 子项</h4>
                    <ul class="custom-list dense-text text-muted" style="margin-left:0.5rem;">
                        <li class="editable"><strong>剔除项：</strong>说明。</li>
                        <li class="editable"><strong>保留项：</strong>说明。</li>
                    </ul>
                </div>
            </div>
        </div>
    </div>
</section>
```

---

## 4. `timeline-sidebar`（时间线+侧栏导图）

**Use for:** Medium-density process continuation pages where the left side has a manageable number of visible steps and the right-side locator can stay compact.
Critical: use `grid-template-columns: minmax(0, 1fr) 260px` and highlight current nodes in Mini-Map.

**Family rule:** if a process section spans multiple slides, continuation slides should usually stay in this family unless the process content itself changes type.

**Diagram role:** the right side is a `mini-map`, not a primary diagram. Keep it compact and orienting.

**Dense-page restriction:** if the left side already has `5+` visible steps, or the step labels are long enough that the page becomes tall, do **not** keep a full-height right sidebar mini-map just for consistency. Switch to `timeline-full`, or redesign the right-side locator into a compact chip / ribbon / small top box instead of a full-height side rail.

**Depth rule:** If a process step naturally contains a second-layer item such as `关键产出 / 控制点 / 输出结果 / why it matters`, prefer putting that layer into `node-extra` instead of dropping it. Do not wait for runtime compaction to invent the second layer for you.

**Alignment default:** start from `content-adaptive`. Use `content-fill` only when the sequence or right-side guide genuinely needs the height. Even then, preserve one rectangular outer frame and do not use fill merely to remove decision-making about spacing.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <h2 class="slide-title reveal editable" style="font-size:var(--h2-size);margin-bottom:1rem;">
            <i data-lucide="git-commit" style="color:var(--accent-blue);"></i>
            NN. 流程标题（续） <span class="text-muted title-meta" style="font-size:0.6em;vertical-align:middle;">[ 阶段标注 ]</span>
        </h2>
        <div class="grid-2 content-adaptive reveal stagger-1" style="grid-template-columns:minmax(0,1fr) 260px;gap:2rem;">
            <!-- Left: step content -->
            <div class="glass-panel accent-blue">
                <h3 class="editable" style="font-size:var(--h3-size);margin-bottom:0;">大阶段一：标题</h3>
                <div class="node-timeline" style="margin-bottom:0.5rem;gap:0.8rem;">
                    <div class="node-item">
                        <div class="node-header">
                            <span class="node-num">[ 1.1 ]</span>
                            <h4 class="editable">步骤标题</h4>
                        </div>
                        <p class="dense-text text-muted editable">完整可见的步骤说明，保留产品名/工具名/技术术语。</p>
                        <div class="node-extra editable">补充细节 / 关键产出 / 控制点（支持性第二层信息，不是主结论）</div>
                    </div>
                    <div class="node-item">
                        <div class="node-header">
                            <span class="node-num">[ 1.2 ]</span>
                            <h4 class="editable">步骤标题</h4>
                        </div>
                        <p class="dense-text text-muted editable">完整可见的步骤说明。</p>
                        <div class="node-extra editable">该步骤的支持性第二层信息。</div>
                    </div>
                </div>
                <h3 class="editable" style="font-size:var(--h3-size);margin-top:0.5rem;margin-bottom:0;">大阶段二：标题</h3>
                <div class="node-timeline" style="gap:0.8rem;">
                    <div class="node-item">
                        <div class="node-header">
                            <span class="node-num">[ 2.1 ]</span>
                            <h4 class="editable">步骤标题</h4>
                        </div>
                        <p class="dense-text text-muted editable">完整可见的步骤说明。</p>
                    </div>
                </div>
            </div>
            <!-- Right: Mermaid Mini-Map -->
            <!-- Active nodes = current slide's steps. Compress others into Z placeholder. -->
            <div class="glass-panel mermaid-stage" style="background:rgba(3,17,29,0.4);height:100%;">
                <div class="data-box" style="flex-grow:1;overflow:hidden;min-height:240px;">
                    <pre class="mermaid" style="background:transparent;margin:0;height:100%;width:100%;">
graph TD
A(1.1 步骤) --> B(1.2 步骤)
B --> C(2.1 步骤)
C -.-> Z[后续阶段 ...]
style A fill:#0A2540,stroke:#26F2FF
style B fill:#0A2540,stroke:#26F2FF
style C fill:#0A2540,stroke:#26F2FF
style Z fill:transparent,stroke:none
                    </pre>
                </div>
            </div>
        </div>
    </div>
</section>
```

**If the right-side guide becomes visually heavier than the left-side steps, or if a large empty canvas appears below it, this layout is no longer the right choice. Switch to `timeline-full` or redesign the locator into a smaller supporting element.**

---

## 5. `process-overview`（流程总览）

**Use for:** Overview slides where the source names multiple explicit stages and the page should show both a visible stage list and a matching overview Mermaid. Best for pages like `研发流程总览`, `能力演进总览`, `实施路径总览`.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <h2 class="slide-title reveal editable" style="font-size:var(--h2-size);margin-bottom:1rem;">
            <i data-lucide="git-commit" style="color:var(--accent-blue);"></i>
            NN. 流程总览标题 <span class="text-muted title-meta" style="font-size:0.6em;vertical-align:middle;">[ 总体机制 ]</span>
        </h2>
        <div class="grid-2 reveal stagger-1" style="grid-template-columns:minmax(0,1.25fr) minmax(320px,0.95fr);align-items:stretch;gap:1.25rem;flex:1;min-height:0;">
            <div class="glass-panel accent-blue" style="height:100%;">
                <p class="dense-text text-muted editable" style="margin-bottom:0.6rem;">总述文字直接可见，说明这套机制覆盖哪些阶段，以及其整体价值。不要只放第一句，要把核心判断完整说出来。</p>
                <div class="node-timeline" style="gap:0.42rem;">
                    <div class="node-item">
                        <div class="node-header"><span class="node-num">[ 1 ]</span><h4 class="editable" style="color:var(--accent-blue);">阶段一</h4></div>
                        <p class="dense-text text-muted editable">阶段一的核心动作与输出。</p>
                    </div>
                    <div class="node-item gold">
                        <div class="node-header"><span class="node-num">[ 2 ]</span><h4 class="editable" style="color:var(--accent-gold);">阶段二</h4></div>
                        <p class="dense-text text-muted editable">阶段二的核心动作与输出。</p>
                    </div>
                    <div class="node-item green">
                        <div class="node-header"><span class="node-num">[ 3 ]</span><h4 class="editable" style="color:var(--accent-green);">阶段三</h4></div>
                        <p class="dense-text text-muted editable">阶段三的核心动作与输出。</p>
                    </div>
                    <div class="node-item">
                        <div class="node-header"><span class="node-num">[ 4 ]</span><h4 class="editable" style="color:white;">阶段四</h4></div>
                        <p class="dense-text text-muted editable">阶段四的核心动作与输出。</p>
                    </div>
                    <div class="node-item gold">
                        <div class="node-header"><span class="node-num">[ 5 ]</span><h4 class="editable" style="color:white;">阶段五</h4></div>
                        <p class="dense-text text-muted editable">阶段五的核心动作与输出。</p>
                    </div>
                    <div class="node-item green">
                        <div class="node-header"><span class="node-num">[ 6 ]</span><h4 class="editable" style="color:white;">阶段六</h4></div>
                        <p class="dense-text text-muted editable">阶段六的核心动作与输出。</p>
                    </div>
                </div>
                <div class="data-box highlight" style="margin-top:0.65rem;">
                    <p class="dense-text text-muted editable">结论句保持可见，用于收束总览页的价值判断。</p>
                </div>
            </div>
            <div class="glass-panel mermaid-stage accent-gold" style="height:100%;">
                <h3 class="editable" style="font-size:var(--h3-size);color:white;">全局导图</h3>
                <div class="data-box" style="flex-grow:1;overflow:hidden;min-height:320px;">
                    <pre class="mermaid" style="background:transparent;margin:0;height:100%;width:100%;">
graph TD
A[阶段一] --> B[阶段二]
B --> C[阶段三]
C --> D[阶段四]
D --> E[阶段五]
E --> F[阶段六]
style A fill:#0A2540,stroke:#26F2FF,color:#fff
style B fill:#0A2540,stroke:#26F2FF,color:#fff
style C fill:#03111D,stroke:#FF7D00,color:#fff
style D fill:#03111D,stroke:#FF7D00,color:#fff
style E fill:#0A2D42,stroke:#14616E,color:#fff
style F fill:transparent,stroke:#FFECD1,color:#fff
                    </pre>
                </div>
                <div class="data-box" style="margin-top:0.65rem;">
                    <p class="dense-text text-muted editable">图和左侧可见阶段必须一一对应，颗粒度保持一致。</p>
                </div>
            </div>
        </div>
    </div>
</section>
```

---

## 6. `timeline-full`（全宽时间线）

**Use for:** Short step-by-step process without a sidebar.

**Family rule:** Use cautiously inside a multi-page process family. If the previous and next pages use `timeline-sidebar` with a right-side mini-map, do not switch to `timeline-full` mid-family unless the page's information type genuinely changes.

**Alignment default:** start from `content-adaptive`; if the stage list and overview diagram truly need the height, then selectively upgrade the outer frame to `content-fill`.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <h2 class="slide-title reveal editable" style="font-size:var(--h2-size);margin-bottom:var(--content-gap);">
            <i data-lucide="ICON" style="color:var(--accent-blue);"></i>
            NN. 流程标题
        </h2>
        <div class="glass-panel accent-blue reveal stagger-1">
            <div class="node-timeline">
                <div class="node-item">
                    <div class="node-header">
                        <span class="node-num">[ 1 ]</span>
                        <h4 class="editable" style="color:var(--accent-blue);">步骤</h4>
                    </div>
                    <p class="dense-text text-muted editable">完整可见说明。</p>
                </div>
                <div class="node-item gold">
                    <div class="node-header">
                        <span class="node-num">[ 2 ]</span>
                        <h4 class="editable" style="color:var(--accent-gold);">步骤</h4>
                    </div>
                    <p class="dense-text text-muted editable">完整可见说明。</p>
                </div>
                <div class="node-item green">
                    <div class="node-header">
                        <span class="node-num">[ 3 ]</span>
                        <h4 class="editable" style="color:var(--accent-green);">步骤</h4>
                    </div>
                    <p class="dense-text text-muted editable">完整可见说明。</p>
                </div>
            </div>
        </div>
    </div>
</section>
```

---

## 7. `pain-solution`（痛点-解法对照）

**Use for:** Pain points vs. solution comparison. Orange/pink for pain, green for solution.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <h2 class="slide-title reveal editable" style="font-size:var(--h2-size);margin-bottom:var(--content-gap);">
            <i data-lucide="zap" class="text-accent"></i>
            NN. 痛点识别与 AI <span class="text-accent">解法</span>
        </h2>
        <div class="grid-2 reveal stagger-1">
            <div class="glass-panel accent-pink">
                <h3 class="editable" style="font-size:var(--h3-size);color:white;">核心痛点</h3>
                <div class="node-timeline">
                    <div class="node-item">
                        <div class="node-header">
                            <span class="node-num">[ P1 ]</span>
                            <h4 class="editable" style="color:white;">痛点标题</h4>
                        </div>
                        <p class="dense-text text-muted editable">痛点描述，量化数据原文保留；若存在总判断，应在本列顶部先可见表达。</p>
                    </div>
                    <div class="node-item">
                        <div class="node-header">
                            <span class="node-num">[ P2 ]</span>
                            <h4 class="editable" style="color:white;">痛点标题</h4>
                        </div>
                        <p class="dense-text text-muted editable">描述。</p>
                    </div>
                </div>
            </div>
            <div class="glass-panel accent-green">
                <h3 class="editable" style="font-size:var(--h3-size);color:white;">AI 解法</h3>
                <div class="node-timeline">
                    <div class="node-item green">
                        <div class="node-header">
                            <span class="node-num">[ S1 ]</span>
                            <h4 class="editable" style="color:var(--accent-green);">解法标题</h4>
                        </div>
                        <p class="dense-text text-muted editable">解法描述，保持可见闭环。</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
```

---

## 8. `kpi-metrics`（指标公式）

**Use for:** Measurement formulas, KPIs, evaluation criteria.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <h2 class="slide-title reveal editable" style="font-size:var(--h2-size);margin-bottom:var(--content-gap);">
            <i data-lucide="bar-chart-2" style="color:var(--accent-blue);"></i>
            NN. 评价指标体系 (KPIs)
        </h2>
        <div class="glass-panel accent-blue reveal stagger-1" style="margin-bottom:var(--element-gap);">
            <h3 class="editable" style="color:white;margin-bottom:0.8rem;">1. 指标名称</h3>
            <div class="data-box highlight" style="margin-bottom:0.5rem;">
                <code class="editable" style="color:var(--accent-gold);font-size:1.1em;display:block;margin-bottom:0.5rem;background:rgba(255,125,0,0.1);padding:0.5rem;border-radius:4px;">
                    [ 公式 ] = 分子 / 分母 × 100%
                </code>
                <p class="dense-text text-muted editable">公式说明，保留原文所有条件和注释。</p>
            </div>
            <ul class="custom-list dense-text text-muted">
                <li class="editable"><strong>达标线：</strong>数值与说明。</li>
                <li class="editable"><strong>排除项：</strong>剥除说明。</li>
            </ul>
        </div>
        <div class="glass-panel accent-gold reveal stagger-2">
            <h3 class="editable" style="color:white;margin-bottom:0.8rem;">2. 第二指标</h3>
            <ul class="custom-list dense-text text-muted">
                <li class="editable"><strong>标准：</strong>说明。</li>
                <li class="editable"><strong>标准：</strong>说明。</li>
            </ul>
        </div>
    </div>
</section>
```

---

## 9. `schedule-horizontal`（横向排期）

**Use for:** Project timeline with phases, dates, and role responsibilities.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <h2 class="slide-title reveal editable" style="font-size:var(--h2-size);margin-bottom:var(--content-gap);">
            <i data-lucide="calendar" style="color:var(--accent-green);"></i>
            NN. 排期与权责
        </h2>
        <div class="h-timeline reveal stagger-1">
            <div class="h-timeline-cols">
                <div class="h-node">
                    <div class="h-node-date">阶段 01 / 日期</div>
                    <div class="glass-panel accent-blue">
                        <h3 class="editable" style="font-size:var(--h3-size);color:white;">阶段名称</h3>
                        <div class="role-badge role-gl">【 组织A 】</div>
                        <ul class="custom-list dense-text text-muted">
                            <li class="editable"><strong>职责：</strong>说明。</li>
                        </ul>
                        <div class="role-badge role-cy">【 组织B 】</div>
                        <ul class="custom-list dense-text text-muted">
                            <li class="editable"><strong>职责：</strong>说明。</li>
                        </ul>
                    </div>
                </div>
                <div class="h-node gold">
                    <div class="h-node-date">阶段 02 / 日期</div>
                    <div class="glass-panel accent-gold">
                        <h3 class="editable" style="font-size:var(--h3-size);color:white;">阶段名称</h3>
                        <div class="role-badge role-gl">【 组织A 】</div>
                        <ul class="custom-list dense-text text-muted">
                            <li class="editable"><strong>职责：</strong>说明。</li>
                        </ul>
                        <div class="role-badge role-cy">【 组织B 】</div>
                        <ul class="custom-list dense-text text-muted">
                            <li class="editable"><strong>职责：</strong>说明。</li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
```

---

## 10. `role-matrix-expanded`（角色职责展开）

**Use for:** Role matrix slides derived from tables like `角色 / 核心定位 / 在流程中的主要职责`. Best when the user needs workflow duties to remain visible rather than hidden in hover.

**Minimum information budget:** Each role unit should keep three visible layers whenever possible: role identity, core positioning, and workflow responsibility. If responsibility copy is too long, split the page instead of collapsing duties into hover-only detail.

**Alignment default:** start from `content-adaptive`; only upgrade to `content-fill` if the page genuinely behaves like a dense matrix or navigable structure.

```html
<section class="slide" id="slide-N">
    <div class="tech-bg"></div>
    <div class="slide-content card">
        <h2 class="slide-title reveal editable" style="font-size:var(--h2-size);margin-bottom:0.8rem;">
            <i data-lucide="layout-grid" style="color:var(--accent-blue);"></i>
            NN. 角色与职责
        </h2>
        <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0.85rem;" class="content-fill reveal stagger-1">
            <div class="glass-panel accent-blue">
                <h3 class="editable" style="font-size:var(--h4-size);color:white;">角色名称</h3>
                <div class="data-box highlight" style="margin-top:0.45rem;">
                    <h4 class="editable" style="color:white;margin-bottom:0.3rem;">核心定位</h4>
                    <p class="dense-text text-muted editable">负责把某类输入转化为可执行输出。</p>
                </div>
                <div class="data-box" style="margin-top:0.45rem;">
                    <h4 class="editable" style="color:white;margin-bottom:0.3rem;">在流程中的主要职责</h4>
                    <ul class="custom-list dense-text text-muted">
                        <li class="editable">职责 1：直接可见，不放进 hover。</li>
                        <li class="editable">职责 2：直接可见，体现该角色在工作流中的位置。</li>
                        <li class="editable">职责 3：若过长，可拆页，不要默认折叠。</li>
                    </ul>
                </div>
            </div>
            <div class="glass-panel accent-gold">
                <h3 class="editable" style="font-size:var(--h4-size);color:white;">角色名称</h3>
                <div class="data-box highlight" style="margin-top:0.45rem;">
                    <h4 class="editable" style="color:white;margin-bottom:0.3rem;">核心定位</h4>
                    <p class="dense-text text-muted editable">核心定位说明。</p>
                </div>
                <div class="data-box" style="margin-top:0.45rem;">
                    <h4 class="editable" style="color:white;margin-bottom:0.3rem;">在流程中的主要职责</h4>
                    <ul class="custom-list dense-text text-muted">
                        <li class="editable">职责 1</li>
                        <li class="editable">职责 2</li>
                        <li class="editable">职责 3</li>
                    </ul>
                </div>
            </div>
            <div class="glass-panel accent-green">
                <h3 class="editable" style="font-size:var(--h4-size);color:white;">角色名称</h3>
                <div class="data-box highlight" style="margin-top:0.45rem;">
                    <h4 class="editable" style="color:white;margin-bottom:0.3rem;">核心定位</h4>
                    <p class="dense-text text-muted editable">核心定位说明。</p>
                </div>
                <div class="data-box" style="margin-top:0.45rem;">
                    <h4 class="editable" style="color:white;margin-bottom:0.3rem;">在流程中的主要职责</h4>
                    <ul class="custom-list dense-text text-muted">
                        <li class="editable">职责 1</li>
                        <li class="editable">职责 2</li>
                        <li class="editable">职责 3</li>
                    </ul>
                </div>
            </div>
            <div class="glass-panel accent-blue">
                <h3 class="editable" style="font-size:var(--h4-size);color:white;">角色名称</h3>
                <div class="data-box highlight" style="margin-top:0.45rem;">
                    <h4 class="editable" style="color:white;margin-bottom:0.3rem;">核心定位</h4>
                    <p class="dense-text text-muted editable">核心定位说明。</p>
                </div>
                <div class="data-box" style="margin-top:0.45rem;">
                    <h4 class="editable" style="color:white;margin-bottom:0.3rem;">在流程中的主要职责</h4>
                    <ul class="custom-list dense-text text-muted">
                        <li class="editable">职责 1</li>
                        <li class="editable">职责 2</li>
                        <li class="editable">职责 3</li>
                    </ul>
                </div>
            </div>
        </div>
        <div class="glass-panel accent-blue reveal stagger-2" style="margin-top:0.75rem;">
            <p class="dense-text text-muted editable">全页总结用于收束矩阵，不替代每个角色的职责内容。</p>
        </div>
    </div>
</section>
```

---

## 11. 自由布局指引（Free-Form Layout）

**当没有任何现有模板能自然匹配内容时，自由设计是正确答案，不是退而求其次。**

### 核心积木块（设计系统保证视觉一致性）

所有自由布局都必须用以下组件搭建，不要脱离设计系统写裸 CSS：

| 积木组件 | 用途 |
|---------|------|
| `.glass-panel` | 基本内容容器（带配色变体 `accent-blue/gold/green/pink`） |
| `.data-box` / `.data-box.highlight` | 嵌套数据块、强调框 |
| `.node-timeline` + `.node-item` | 纵向步骤列表（带颜色变体 `.gold` / `.green`） |
| `.custom-list` | 自定义 bullet list（代替浏览器默认样式） |
| `<pre class="mermaid">` | 任意流程图 / 架构图 / 导图 |
| `.solid-tag` | 标签徽章 |
| `.number-badge` | 圆形序号图标 |
| CSS Grid 自定义列宽 | `grid-template-columns: Xfr Yfr` 拉任意比例 |

### 自由设计思路示例

**示例 A — 一图为主（Big Visual）**  
内容核心是一张复杂架构图，文字说明为辅：
```html
<div style="display:grid;grid-template-columns:1fr 2fr;gap:2rem;height:100%;">
    <div style="display:flex;flex-direction:column;gap:1rem;">
        <div class="glass-panel accent-blue"><!-- 关键结论文字 --></div>
        <div class="glass-panel accent-gold"><!-- 补充说明 --></div>
    </div>
    <div class="glass-panel mermaid-stage">
        <div class="data-box" style="flex-grow:1;min-height:320px;overflow:hidden;">
            <pre class="mermaid" style="height:100%;width:100%;"><!-- 大型 Mermaid 图 --></pre>
        </div>
    </div>
</div>
```

**示例 B — 四象限矩阵（Quad Grid）**  
内容本质是 2×2 评估矩阵（不是三卡片，不是对比双栏）：
```html
<div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:1.2rem;flex:1;">
    <div class="glass-panel accent-blue"><!-- 象限 A --></div>
    <div class="glass-panel accent-gold"><!-- 象限 B --></div>
    <div class="glass-panel accent-green"><!-- 象限 C --></div>
    <div class="glass-panel accent-pink"><!-- 象限 D --></div>
</div>
```

**示例 C — 叙事通栏（Narrative Full-Width）**  
内容是一段较长的叙事分析或引言，无法用卡片切割：
```html
<div class="glass-panel accent-blue" style="flex:1;justify-content:flex-start;">
    <div class="data-box highlight" style="margin-bottom:1.5rem;">
        <p style="font-size:var(--h3-size);color:white;">核心论点</p>
    </div>
    <ul class="custom-list text-muted">
        <li class="editable">...</li>
    </ul>
</div>
```

**示例 D — 中央聚焦（Center Focus）**  
单一核心结论 / 决策 / 数字，四周无需太多文字：
```html
<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;flex:1;gap:2rem;">
    <!-- LINT: center-focus -->
    <div class="data-box highlight" style="text-align:center;padding:3rem 4rem;">
        <p class="editable" style="font-size:var(--h2-size);color:var(--accent-gold);font-weight:bold;">核心数字或结论</p>
        <p class="text-muted editable">支撑说明</p>
    </div>
    <div style="display:flex;gap:2rem;">
        <div class="glass-panel accent-blue" style="min-width:200px;"><!-- 佐证1 --></div>
        <div class="glass-panel accent-green" style="min-width:200px;"><!-- 佐证2 --></div>
    </div>
</div>
```

### 自由设计的必须遵守项

即使完全自由发挥，以下规则**不可打破**：
1. 必须套在 `<section class="slide"><div class="tech-bg">` + `<div class="slide-content card">` 结构中
2. 内容区域高度使用 `flex:1` 或 `max-height: 100%`（不要写 px 固定高度）
3. 配色只使用 `var(--accent-blue/gold/green/pink)` 及 `var(--bg-*)` 变量，不直接写颜色值
4. 字号只用 `var(--title/h2/h3/h4/body/small-size)` 变量
5. 所有可编辑文字节点加 `class="editable"`
