(function (runtime) {
    runtime.CompactPreviewManager = class CompactPreviewManager {
        constructor() {
            this.tipEl = document.getElementById('slide-tooltip');
            this.tipTimer = null;
        }

        init() {
            document.querySelectorAll('.node-item').forEach((item) => {
                const extra = item.querySelector('.node-extra');
                if (!extra || !extra.innerHTML.trim()) return;
                item.classList.add('use-accordion');
            });

            document.querySelectorAll('.glass-panel').forEach((panel) => {
                const extra = panel.querySelector('.card-extra');
                if (!extra || !extra.innerHTML.trim()) return;
                panel.classList.add('use-accordion');
            });

            this.refresh();
            window.addEventListener('resize', () => this.refresh());

            if (this.tipEl) {
                this.tipEl.addEventListener('mouseenter', () => clearTimeout(this.tipTimer));
                this.tipEl.addEventListener('mouseleave', () => this.hideTip());
            }
        }

        hideTip() {
            if (!this.tipEl) return;
            this.tipTimer = setTimeout(() => this.tipEl.classList.remove('visible'), 160);
        }

        isSlideOverflowing(el) {
            let parent = el;
            while (parent && !parent.classList.contains('slide')) parent = parent.parentElement;
            if (!parent) return false;
            const content = parent.querySelector('.slide-content');
            return content ? content.scrollHeight > content.clientHeight * 1.02 : false;
        }

        getSlideMetrics(el) {
            let parent = el;
            while (parent && !parent.classList.contains('slide')) parent = parent.parentElement;
            if (!parent) return null;
            const content = parent.querySelector('.slide-content');
            if (!content) return null;
            const spare = Math.max(0, content.clientHeight - content.scrollHeight);
            return {
                content,
                spare,
                ratio: content.clientHeight ? spare / content.clientHeight : 0
            };
        }

        blockHasSpareSpace(block) {
            const blockSpare = Math.max(0, block.clientHeight - block.scrollHeight);
            if (blockSpare > 96) return true;
            const metrics = this.getSlideMetrics(block);
            if (!metrics) return false;
            return metrics.spare > 120 || metrics.ratio > 0.12;
        }

        shouldCompactBlock(block, lineCount) {
            if (block.closest('.no-compact')) return false;
            if (lineCount <= 3.25) return false;
            if (this.isSlideOverflowing(block)) return true;
            return !this.blockHasSpareSpace(block);
        }

        enableCompactPreviews(selector, extraSelector) {
            document.querySelectorAll(selector).forEach((block) => {
                block.classList.remove('compact-expand');
                if (block.querySelector(extraSelector)) return;

                const paragraph = block.querySelector(':scope > p.dense-text');
                if (!paragraph) return;
                paragraph.classList.remove('compact-preview');

                const lineHeight = parseFloat(getComputedStyle(paragraph).lineHeight);
                if (!lineHeight) return;

                const lineCount = paragraph.scrollHeight / lineHeight;
                if (!this.shouldCompactBlock(block, lineCount)) return;

                block.classList.add('compact-expand');
                paragraph.classList.add('compact-preview');
            });
        }

        refresh() {
            this.enableCompactPreviews('.node-item', '.node-extra');
            this.enableCompactPreviews('.glass-panel', '.card-extra');
        }
    };
})(window.HtmlSlidesRuntime = window.HtmlSlidesRuntime || {});
