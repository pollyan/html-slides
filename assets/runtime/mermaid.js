(function (runtime) {
    runtime.cacheMermaidSources = function cacheMermaidSources() {
        document.querySelectorAll('pre.mermaid').forEach((block) => {
            if (!block.dataset.source) {
                block.dataset.source = block.textContent.trim();
            }
        });
    };

    runtime.renderMermaids = async function renderMermaids(themeConfig) {
        if (!window.mermaid) return;

        const blocks = Array.from(document.querySelectorAll('pre.mermaid'));
        if (!blocks.length) return;

        mermaid.initialize({
            startOnLoad: false,
            theme: 'base',
            themeVariables: themeConfig.mermaid
        });

        blocks.forEach((block) => {
            const source = block.dataset.source || block.textContent.trim();
            block.removeAttribute('data-processed');
            block.innerHTML = '';
            block.textContent = source;
        });

        try {
            await mermaid.run({ nodes: blocks });
        } catch (error) {
            console.error('Mermaid render failed:', error);
        }
    };
})(window.HtmlSlidesRuntime = window.HtmlSlidesRuntime || {});
