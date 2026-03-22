(function (runtime) {
    document.addEventListener('DOMContentLoaded', async () => {
        runtime.cacheMermaidSources();

        window.editor = new runtime.SlideEditor();

        const slides = document.querySelectorAll('.slide');
        const revealManager = new runtime.RevealManager();
        const navigationManager = new runtime.NavigationManager(slides);
        const compactPreviewManager = new runtime.CompactPreviewManager();
        const fullscreenManager = new runtime.FullscreenManager();

        revealManager.init();
        navigationManager.init();
        compactPreviewManager.init();
        fullscreenManager.init();

        const themeManager = new runtime.ThemeManager(async (theme) => {
            await runtime.renderMermaids(theme);
            compactPreviewManager.refresh();
        });
        themeManager.init();
        window.themeManager = themeManager;

        runtime.refreshLucideIcons();
        runtime.scheduleTitleFit();
        await runtime.renderMermaids(themeManager.themes[themeManager.currentTheme]);
        compactPreviewManager.refresh();
        runtime.scheduleTitleFit();
        setTimeout(() => compactPreviewManager.refresh(), 120);
        setTimeout(() => {
            compactPreviewManager.refresh();
            runtime.scheduleTitleFit();
        }, 600);

        window.addEventListener('resize', () => runtime.scheduleTitleFit());
    });
})(window.HtmlSlidesRuntime = window.HtmlSlidesRuntime || {});
