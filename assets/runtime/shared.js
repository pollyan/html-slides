(function (runtime) {
    const deckKey = decodeURIComponent(window.location.pathname || document.title || 'slides');
    const slideThemeBundle = /* THEME_DATA_INJECT */ { default: 'bonfire-dark', themes: {} };
    const titleSelector = '.slide-content > h1, .slide-content > h2, .slide-title';
    let titleFitFrame = 0;

    runtime.DECK_KEY = deckKey;
    runtime.SLIDE_THEME_BUNDLE = slideThemeBundle;
    runtime.refreshLucideIcons = function refreshLucideIcons() {
        if (window.lucide && typeof window.lucide.createIcons === 'function') {
            window.lucide.createIcons();
        }
    };
    runtime.getActiveElementSafe = function getActiveElementSafe() {
        return document.activeElement || document.body;
    };

    function ensureHeadingBaseline(element) {
        if (!element.dataset.baseFontSize) {
            element.dataset.baseFontSize = element.style.fontSize || '';
        }
        if (!element.dataset.baseLetterSpacing) {
            element.dataset.baseLetterSpacing = element.style.letterSpacing || '';
        }
        element.style.fontSize = element.dataset.baseFontSize;
        element.style.letterSpacing = element.dataset.baseLetterSpacing;
    }

    function fitHeading(element) {
        if (!(element instanceof HTMLElement) || !element.isConnected) return;

        ensureHeadingBaseline(element);

        if (element.querySelector('br')) return;

        const tagName = element.tagName.toLowerCase();
        const computed = window.getComputedStyle(element);
        let fontSize = parseFloat(computed.fontSize);
        if (!Number.isFinite(fontSize)) return;

        const minSize = tagName === 'h1'
            ? Math.max(fontSize * 0.76, 36)
            : Math.max(fontSize * 0.78, 28);

        const baseLetterSpacing = parseFloat(computed.letterSpacing);
        let letterSpacing = Number.isFinite(baseLetterSpacing) ? baseLetterSpacing : 0;
        const minLetterSpacing = -0.045 * fontSize;
        const prevWhiteSpace = element.style.whiteSpace;
        const prevTextWrap = element.style.textWrap;
        const prevMaxWidth = element.style.maxWidth;

        element.style.whiteSpace = 'nowrap';
        element.style.textWrap = 'nowrap';
        element.style.maxWidth = '100%';

        while (fontSize > minSize && element.scrollWidth > element.clientWidth + 1) {
            fontSize -= 1;
            element.style.fontSize = `${fontSize}px`;
        }

        while (element.scrollWidth > element.clientWidth + 1 && letterSpacing > minLetterSpacing) {
            letterSpacing -= 0.2;
            element.style.letterSpacing = `${letterSpacing}px`;
        }

        element.style.whiteSpace = prevWhiteSpace;
        element.style.textWrap = prevTextWrap;
        element.style.maxWidth = prevMaxWidth;
    }

    runtime.fitSlideHeadings = function fitSlideHeadings(root = document) {
        root.querySelectorAll(titleSelector).forEach((element) => fitHeading(element));
    };

    runtime.scheduleTitleFit = function scheduleTitleFit(root = document) {
        if (titleFitFrame) {
            window.cancelAnimationFrame(titleFitFrame);
        }
        titleFitFrame = window.requestAnimationFrame(() => {
            runtime.fitSlideHeadings(root);
            titleFitFrame = 0;
        });
    };
})(window.HtmlSlidesRuntime = window.HtmlSlidesRuntime || {});
