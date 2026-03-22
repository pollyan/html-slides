# Design System: Dark Night Bonfire

This is the **fixed** design system for all html-slides output.

This document is a **reference view** of the design tokens and CSS system.
For actual generated output, the runtime source of truth is `assets/styles.css`.
If you update styling behavior, patch `assets/styles.css` first and then sync this document if needed.

## Color Palette

```
Deep Navy (background) : #001424
Card Dark              : #041F32
Accent Box             : #0A2D42
Hermès Orange (main)   : #FF7D00  → var(--accent-blue)   [intentional naming]
Cream Gold             : #FFECD1  → var(--accent-gold)
Teal Green (success)   : #14616E  → var(--accent-green)
Burnt Red (danger/pain): #78290F  → var(--accent-pink)
Text White             : #F8FAFC
Text Muted             : rgba(255,236,209,0.7)
Glass BG               : rgba(4,31,50,0.85)
```

## Full CSS Block (copy verbatim into `<style>`)

```css
/* ============================================================
   VIEWPORT FITTING & BASE RESET
   ============================================================ */
*, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }

html, body {
    height: 100%;
    overflow-x: hidden;
    background-color: var(--bg-dark);
    color: var(--text-light);
    font-family: 'Space Grotesk', system-ui, -apple-system, sans-serif;
    scroll-snap-type: y mandatory;
    scroll-behavior: smooth;
}

/* ============================================================
   CSS CUSTOM PROPERTIES (THEME)
   ============================================================ */
:root {
    --bg-dark:       #001424;
    --bg-card:       #041F32;
    --bg-accent-box: #0A2D42;
    --glass-bg:      rgba(4, 31, 50, 0.85);
    --accent-blue:   #FF7D00;   /* main accent: Hermès orange */
    --accent-gold:   #FFECD1;   /* secondary: cream gold */
    --accent-green:  #14616E;   /* success / sign-off scenes */
    --accent-pink:   #78290F;   /* pain points / risks */
    --text-light:    #F8FAFC;
    --text-muted:    rgba(255, 236, 209, 0.7);

    /* Typography — all use clamp() for responsive scaling */
    --title-size:  clamp(2.6rem, 5vw, 4.4rem);
    --h2-size:     clamp(2.2rem, 4vw, 3.5rem);
    --h3-size:     clamp(1.8rem, 2.8vw, 2.5rem);
    --h4-size:     clamp(1.18rem, 1.6vw, 1.52rem);
    --body-size:   clamp(1.08rem, 1.45vw, 1.32rem);
    --small-size:  clamp(0.88rem, 1vw, 1.02rem);

    /* Spacing — sync with font increases */
    --slide-padding: clamp(1.5rem, 3vw, 2.5rem);
    --content-gap:   clamp(1rem, 1.5vw, 1.5rem);
    --element-gap:   clamp(0.6rem, 1vw, 1rem);
}

/* ============================================================
   SLIDE STRUCTURE
   ============================================================ */
.slide {
    width: 100vw;
    height: 100vh;
    height: 100dvh;
    overflow: hidden;
    scroll-snap-align: start;
    display: flex;
    flex-direction: column;
    position: relative;
}

.slide-content {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
    max-height: 100%;
    overflow: hidden;
    padding: var(--slide-padding);
    z-index: 2;
}

.card, .container, .content-box {
    max-width: min(96vw, 1500px);
    max-height: 100%;
    margin: 0 auto;
    width: 100%;
}

/* ============================================================
   GRID LAYOUTS
   ============================================================ */
.grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: var(--element-gap);
}

.grid-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: var(--element-gap);
}

/* ============================================================
   TYPOGRAPHY
   ============================================================ */
h1, h2, h3, h4 {
    margin: 0;
    font-weight: 700;
    line-height: 1.3;
}
h1 { font-size: var(--title-size); }
h2 { font-size: var(--h2-size); }
h3 { font-size: var(--h3-size); }
h4 { font-size: var(--h4-size); line-height: 1.35; }

p {
    margin: 0;
    line-height: 1.6;
    font-size: var(--body-size);
}

/* Text utility classes */
.text-accent { color: var(--accent-blue); }
.text-gold   { color: var(--accent-gold); }
.text-muted  { color: var(--text-muted); }
.dense-text  { font-size: var(--small-size); line-height: 1.6; }

/* Strong text highlights — critical for dark backgrounds */
strong {
    color: #ffffff;
    font-weight: 700;
    text-shadow: 0 0 1px rgba(255, 255, 255, 0.4);
}
strong.hl-blue  { color: var(--accent-blue); text-shadow: 0 0 8px rgba(255, 125, 0, 0.4); }
strong.hl-gold  { color: var(--accent-gold); text-shadow: 0 0 8px rgba(255, 236, 209, 0.4); }
strong.hl-green { color: var(--accent-green); text-shadow: 0 0 8px rgba(20, 97, 110, 0.4); }
strong.hl-pink  { color: var(--accent-pink); }

/* ============================================================
   BACKGROUND: Dot Pattern
   ============================================================ */
.tech-bg {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background-color: var(--bg-dark);
    background-image: url("data:image/svg+xml,%3Csvg width='40' height='40' viewBox='0 0 40 40' xmlns='http://www.w3.org/2000/svg'%3E%3Ccircle cx='20' cy='20' r='1' fill='%23FF7D00' fill-opacity='0.15'/%3E%3C/svg%3E");
    z-index: 1;
}

/* ============================================================
   GLASS PANEL COMPONENT
   ============================================================ */
.glass-panel {
    background-color: var(--glass-bg);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 4px;
    padding: var(--content-gap);
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4);
    display: flex;
    flex-direction: column;
    gap: var(--element-gap);
    position: relative;
    overflow: hidden;
    transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

/* Color accent bar on top */
.glass-panel::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
    background-color: var(--accent-blue);
}
.glass-panel.accent-gold::before   { background-color: var(--accent-gold); }
.glass-panel.accent-green::before  { background-color: var(--accent-green); }
.glass-panel.accent-pink::before   { background-color: var(--accent-pink); }

/* Hover Spotlight Effect */
.glass-panel:hover {
    transform: translateY(-4px) scale(1.01);
    background-color: rgba(10, 45, 66, 0.95);
    border: 1px solid rgba(255, 236, 209, 0.2);
    box-shadow: 0 25px 50px rgba(0, 0, 0, 0.6);
    z-index: 10;
}
.glass-panel.accent-blue:hover  { box-shadow: 0 25px 50px rgba(0,0,0,0.5), 0 0 30px rgba(255,125,0,0.2); border-color: rgba(255,125,0,0.5); }
.glass-panel.accent-gold:hover  { box-shadow: 0 25px 50px rgba(0,0,0,0.5), 0 0 30px rgba(255,236,209,0.2); border-color: rgba(255,236,209,0.5); }
.glass-panel.accent-green:hover { box-shadow: 0 25px 50px rgba(0,0,0,0.5), 0 0 30px rgba(20,97,110,0.2); border-color: rgba(20,97,110,0.5); }
.glass-panel.accent-pink:hover  { box-shadow: 0 25px 50px rgba(0,0,0,0.5), 0 0 30px rgba(120,41,15,0.2); border-color: rgba(120,41,15,0.5); }

/* Dim siblings (spotlight stage effect) */
.slide-content:has(.glass-panel:hover) .glass-panel:not(:hover) {
    opacity: 0.4;
    transform: scale(0.98);
}

/* ============================================================
   ATOM COMPONENTS
   ============================================================ */
.number-badge {
    display: inline-flex;
    width: clamp(2rem, 3vw, 3rem);
    height: clamp(2rem, 3vw, 3rem);
    background-color: var(--accent-blue);
    color: white;
    align-items: center;
    justify-content: center;
    border-radius: 2px;
    font-weight: 700;
    font-size: var(--h3-size);
    flex-shrink: 0;
}

.solid-tag {
    background-color: var(--accent-blue);
    color: white;
    padding: 0.3rem 0.8rem;
    border-radius: 2px;
    font-size: var(--small-size);
    font-weight: 700;
    display: inline-block;
    letter-spacing: 0.5px;
}
.solid-tag.outline {
    background-color: transparent;
    border: 1px solid var(--accent-blue);
    color: var(--accent-blue);
}

.data-box {
    background-color: var(--bg-accent-box);
    padding: 1rem 1.2rem;
    border-radius: 2px;
    border-left: 3px solid var(--text-muted);
}
.data-box.highlight { border-left-color: var(--accent-gold); }

.inline-code {
    font-family: ui-monospace, SFMono-Regular, monospace;
    background-color: rgba(255, 255, 255, 0.08);
    padding: 0.1em 0.4em;
    border-radius: 2px;
    color: var(--accent-gold);
    font-size: 0.9em;
}

ul.custom-list {
    list-style: none;
    padding: 0;
    margin: 0;
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
}
ul.custom-list li {
    position: relative;
    padding-left: 1.5rem;
    font-size: var(--body-size);
    line-height: 1.35;
}
ul.custom-list li::before {
    content: "›";
    position: absolute;
    left: 0;
    top: -2px;
    font-size: 1.2em;
    color: var(--accent-blue);
    font-weight: bold;
}

/* Role Badges (no emoji!) */
.role-badge {
    display: inline-block;
    padding: 4px 10px;
    font-size: var(--body-size);
    font-weight: bold;
    letter-spacing: 1px;
    border-radius: 4px;
    margin-bottom: 10px;
    font-family: ui-monospace, monospace;
}
.role-gl {
    background-color: rgba(255, 255, 255, 0.1);
    color: var(--text-light);
    border-left: 2px solid var(--text-muted);
}
.role-cy {
    background-color: rgba(255, 236, 209, 0.15);
    color: var(--accent-gold);
    border-left: 2px solid var(--accent-gold);
}

.indicator {
    display: inline-block;
    width: 8px;
    height: 8px;
    background-color: var(--accent-blue);
    border-radius: 50%;
    margin-right: 8px;
    margin-bottom: 2px;
}

/* ============================================================
   LUCIDE ICONS (global alignment)
   ============================================================ */
.lucide {
    width: 1.15em;
    height: 1.15em;
    vertical-align: -0.15em;
    display: inline-block;
    margin-right: 0.25em;
    stroke-width: 2.25;
    transition: transform 0.3s ease, stroke 0.3s ease;
}

/* ============================================================
   TIMELINE: VERTICAL (node-timeline)
   Used for step-by-step process flows
   ============================================================ */
.node-timeline {
    display: flex;
    flex-direction: column;
    position: relative;
    padding-left: 1.8rem;
    gap: 0.45rem;
}
.node-timeline::before {
    content: '';
    position: absolute;
    top: 0.5rem;
    bottom: 1rem;
    left: 0.5rem;
    width: 2px;
    background-color: rgba(255, 255, 255, 0.1);
}

.node-item {
    position: relative;
    background: var(--bg-card);
    padding: 0.45rem 1rem;
    border-radius: 2px;
    border-left: 3px solid var(--bg-card);
    transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
    cursor: default;
}
.node-item:hover {
    transform: translateX(4px) scale(1.01);
    border-left-color: var(--accent-blue);
    background: var(--bg-accent-box);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.4);
    z-index: 10;
}
.node-timeline:has(.node-item:hover) .node-item:not(:hover) {
    opacity: 0.4;
    transform: translateX(-2px);
}
.node-item::before {
    content: '';
    position: absolute;
    top: 1.2rem;
    left: -1.9rem;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background-color: var(--bg-card);
    border: 2px solid var(--accent-blue);
    z-index: 1;
}
.node-item.gold:hover      { border-left-color: var(--accent-gold); }
.node-item.gold::before    { border-color: var(--accent-gold); }
.node-item.green:hover     { border-left-color: var(--accent-green); }
.node-item.green::before   { border-color: var(--accent-green); }

.node-header {
    display: flex;
    align-items: flex-start;
    gap: 0.6rem;
    margin-bottom: 0.2rem;
}
.node-num {
    font-family: ui-monospace, monospace;
    font-size: 0.8em;
    color: var(--text-muted);
    font-weight: 700;
}
.compact-preview {
    display: -webkit-box;
    -webkit-box-orient: vertical;
    -webkit-line-clamp: 3;
    overflow: hidden;
    text-overflow: ellipsis;
}
.node-item.compact-expand:hover > .compact-preview,
.glass-panel.compact-expand:hover > .compact-preview {
    display: block;
    -webkit-line-clamp: unset;
    overflow: visible;
}
.mermaid-stage {
    justify-content: flex-start !important;
    align-items: stretch !important;
    min-width: 0;
}
.mermaid-stage .data-box {
    width: 100%;
    min-width: 0;
    display: flex;
    align-items: center;
    justify-content: center;
}
.mermaid-stage pre.mermaid {
    width: 100%;
    max-width: none;
}
.mermaid-stage pre.mermaid svg {
    width: 100% !important;
    height: auto !important;
    max-width: none !important;
    display: block;
}

/* ============================================================
   ACCORDION: Hover-expand detail content (no tooltip fallback)
   Default: use-accordion on every .node-item and .glass-panel that has extras
   ============================================================ */
.node-extra, .card-extra {
    max-height: 0;
    opacity: 0;
    overflow: hidden;
    transition: max-height 0.45s ease-in-out, opacity 0.35s ease-in-out,
                padding 0.3s ease-in-out, margin 0.3s ease-in-out;
    font-size: 0.88em;
    border-top: 1px dashed rgba(255, 255, 255, 0.1);
    padding-top: 0;
    line-height: 1.6;
    color: rgba(255, 255, 255, 0.75);
}
.node-item.use-accordion:hover .node-extra {
    max-height: 500px;
    opacity: 1;
    padding-top: 0.6rem;
    margin-top: 0.5rem;
    color: var(--text-light);
}
.glass-panel.use-accordion:hover .card-extra {
    max-height: 500px;
    opacity: 1;
    padding-top: 0.8rem;
    margin-top: 0.6rem;
    color: var(--text-light);
}

/* ============================================================
   FLOATING TOOLTIP BUBBLE (fallback for tight slides)
   Only activated by JS when isSlideOverflowing() is true
   ============================================================ */
#slide-tooltip {
    position: fixed;
    z-index: 9999;
    max-width: 520px;
    min-width: 280px;
    background: #03111D;
    border: 2px solid var(--accent-blue);
    border-top: 4px solid var(--accent-blue);
    border-radius: 8px;
    padding: 1.4rem 1.8rem;
    font-size: clamp(1.05rem, 1.4vw, 1.25rem);
    line-height: 1.8;
    color: #F0F4F8;
    box-shadow: 0 0 0 4px rgba(255,125,0,0.15), 0 28px 70px rgba(0,0,0,0.95), 0 0 50px rgba(255,125,0,0.2);
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
    transition: opacity 0.18s ease, visibility 0.18s ease,
                transform 0.32s cubic-bezier(0.34, 1.56, 0.64, 1);
    transform: scale(0.78) translateY(12px);
}
#slide-tooltip.visible {
    opacity: 1;
    visibility: visible;
    transform: scale(1) translateY(0);
    pointer-events: auto;
}
#slide-tooltip::before {
    content: '◈  详细说明  ◈';
    position: absolute;
    top: -1px;
    left: 50%;
    transform: translateX(-50%);
    background: var(--accent-blue);
    color: #03111D;
    font-size: 0.68em;
    font-weight: 700;
    font-family: ui-monospace, monospace;
    padding: 2px 14px;
    border-radius: 0 0 6px 6px;
    letter-spacing: 1px;
    white-space: nowrap;
}

/* ============================================================
   TIMELINE: HORIZONTAL (schedule / h-timeline)
   Used for project schedule / Gantt-style slides
   ============================================================ */
.h-timeline {
    position: relative;
    padding-top: 3.5rem;
}
.h-timeline::before {
    content: '';
    position: absolute;
    top: 0;
    left: 5%;
    right: 5%;
    height: 4px;
    background-color: rgba(255, 255, 255, 0.2);
}
.h-timeline-cols {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: var(--element-gap);
}
.h-node { position: relative; }
.h-node::before {
    content: '';
    position: absolute;
    top: -4.125rem;
    left: 50%;
    transform: translateX(-50%);
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: var(--bg-card);
    border: 4px solid var(--accent-blue);
    box-shadow: 0 0 15px var(--accent-blue);
}
.h-node-date {
    position: absolute;
    top: -6rem;
    width: 100%;
    text-align: center;
    color: white;
    font-size: 1.15rem;
    font-weight: 800;
    letter-spacing: 2px;
    text-shadow: 0 0 10px rgba(255, 255, 255, 0.4);
    font-family: 'Space Grotesk', system-ui, sans-serif;
}
.h-node.gold::before  { border-color: var(--accent-gold); box-shadow: 0 0 15px var(--accent-gold); }
.h-node.green::before { border-color: var(--accent-green); box-shadow: 0 0 15px var(--accent-green); }

/* ============================================================
   ANIMATIONS (reveal on scroll)
   ============================================================ */
.reveal {
    opacity: 0;
    transform: translateY(20px);
    transition: opacity 0.6s cubic-bezier(0.16, 1, 0.3, 1),
                transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
}
.reveal.active { opacity: 1; transform: translateY(0); }
.stagger-1 { transition-delay: 0.1s; }
.stagger-2 { transition-delay: 0.2s; }

/* ============================================================
   EDITOR UI
   ============================================================ */
.edit-hotzone {
    position: fixed;
    top: 0; left: 0;
    width: 80px; height: 80px;
    z-index: 10000;
    cursor: pointer;
}
.edit-toggle {
    position: fixed;
    top: 20px; left: 20px;
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.3s ease;
    z-index: 10001;
    background: var(--bg-card);
    border: 1px solid var(--accent-blue);
    color: white;
    padding: 8px 16px;
    border-radius: 2px;
    cursor: pointer;
    font-size: 13px;
    font-weight: bold;
    letter-spacing: 1px;
    font-family: ui-monospace, monospace;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
    text-transform: uppercase;
}
.edit-toggle.show, .edit-toggle.active { opacity: 1; pointer-events: auto; }
.edit-toggle:hover { background: var(--accent-blue); }

[contenteditable="true"] {
    outline: 1px dashed rgba(37, 99, 235, 0.8) !important;
    outline-offset: 4px;
    background-color: rgba(255, 255, 255, 0.05);
    min-width: 1em;
}

/* ============================================================
   FULLSCREEN BUTTON
   ============================================================ */
#fsToggle {
    position: fixed;
    top: 20px; right: 50px;
    opacity: 0.65;
    z-index: 10001;
    background: var(--bg-card);
    border: 1px solid rgba(255, 255, 255, 0.2);
    color: white;
    padding: 8px 16px;
    border-radius: 2px;
    cursor: pointer;
    font-size: 13px;
    font-weight: bold;
    letter-spacing: 1px;
    font-family: ui-monospace, monospace;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
    text-transform: uppercase;
    transition: opacity 0.3s ease, background 0.2s ease, border-color 0.2s ease;
}
#fsToggle:hover        { opacity: 1; background: var(--accent-blue); border-color: var(--accent-blue); }
#fsToggle.fs-active    { border-color: var(--accent-gold); color: var(--accent-gold); opacity: 0.8; }
#fsToggle.fs-active:hover { background: var(--accent-gold); color: var(--bg-dark); border-color: var(--accent-gold); }

/* ============================================================
   NAV DOTS (right side progress indicator)
   ============================================================ */
.nav-dots {
    position: fixed;
    right: 20px;
    top: 50%;
    transform: translateY(-50%);
    display: flex;
    flex-direction: column;
    gap: 12px;
    z-index: 100;
}
.nav-dot {
    width: 10px; height: 10px;
    background-color: transparent;
    border: 2px solid rgba(255, 255, 255, 0.2);
    cursor: pointer;
    transition: all 0.3s ease;
    transform: rotate(45deg);
}
.nav-dot.active {
    background-color: var(--accent-blue);
    border-color: var(--accent-blue);
    transform: scale(1.2) rotate(45deg);
}

/* ============================================================
   RESPONSIVE BREAKPOINTS
   ============================================================ */
@media (max-width: 900px) {
    .grid-2, .grid-3 { grid-template-columns: 1fr; }
    .h-timeline::before, .h-node::before { display: none; }
    .h-node-date { position: relative; top: 0; text-align: left; margin-bottom: 0.5rem; }
    .h-node { padding-top: 0; }
    .nav-dots { display: none; }
}
@media (max-height: 750px) {
    :root {
        --slide-padding: clamp(1rem, 3vw, 2rem);
        --content-gap:   clamp(0.8rem, 1.5vw, 1.2rem);
        --element-gap:   clamp(0.6rem, 1vw, 1rem);
    }
    .node-item { padding: 0.6rem 1rem; margin-bottom: 0; gap: 0.2rem; }
    .node-timeline { gap: 0.6rem; }
}
@media (max-height: 600px) {
    :root {
        --slide-padding: clamp(0.8rem, 2.5vw, 2rem);
        --content-gap:   clamp(0.6rem, 1vw, 1.2rem);
        --title-size:    clamp(1.8rem, 4vw, 3rem);
        --body-size:     clamp(1rem, 1.2vw, 1.3rem);
    }
    .nav-dots { display: none; }
}
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.2s !important;
    }
    html { scroll-behavior: auto; }
}
```

## Mermaid Configuration

Always initialize Mermaid with this exact config (from boilerplate.md, already included):

```javascript
mermaid.initialize({
    startOnLoad: true,
    theme: 'base',
    themeVariables: {
        primaryColor:       'transparent',
        primaryTextColor:   '#E2E8F0',
        primaryBorderColor: '#26F2FF',
        lineColor:          '#536B84',
        secondaryColor:     '#FF7D00',
        tertiaryColor:      '#03111D',
        fontFamily:         '"Space Grotesk", sans-serif'
    }
});
```

## Color Emotional Coding (for node accents)

| Color class | Use case |
|-------------|----------|
| `accent-blue` (orange) | Primary content, main flow, setup phases |
| `accent-gold` (cream)  | Core milestones, ROI, key deliverables |
| `accent-green` (teal)  | Sign-off, quality achieved, completion |
| `accent-pink` (red)    | Pain points, risks, challenges |
