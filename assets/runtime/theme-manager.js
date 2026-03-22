(function (runtime) {
    class ThemeManager {
        constructor(onThemeChange) {
            this.onThemeChange = onThemeChange;
            this.storageKey = `slide-theme:${runtime.DECK_KEY}`;
            this.defaultTheme = runtime.SLIDE_THEME_BUNDLE.default || 'bonfire-dark';
            this.currentTheme = this.defaultTheme;
            this.themes = runtime.SLIDE_THEME_BUNDLE.themes || {};
        }

        init() {
            this.toggleBtn = document.getElementById('themeToggle');
            this.switcher = document.getElementById('themeSwitcher');
            this.popover = document.getElementById('themePopover');
            if (!this.toggleBtn || !this.switcher || !this.popover) return;

            const savedTheme = localStorage.getItem(this.storageKey);
            const presetTheme = document.documentElement.dataset.theme;
            const nextTheme = savedTheme || presetTheme || this.defaultTheme;
            this.currentTheme = this.themes[nextTheme] ? nextTheme : this.defaultTheme;

            this.renderSwatches();
            this.applyTheme(this.currentTheme, { persist: false, rerender: false });

            this.toggleBtn.addEventListener('click', (event) => {
                event.stopPropagation();
                this.switcher.classList.toggle('open');
            });

            this.popover.addEventListener('click', (event) => event.stopPropagation());

            document.addEventListener('click', (event) => {
                if (!this.switcher.contains(event.target)) {
                    this.closePopover();
                }
            });

            document.addEventListener('keydown', (event) => {
                if (event.key === 'Escape') this.closePopover();
            });
        }

        renderSwatches() {
            this.popover.innerHTML = '';

            Object.entries(this.themes).forEach(([key, theme]) => {
                const button = document.createElement('button');
                button.type = 'button';
                button.className = 'theme-swatch';
                button.dataset.theme = key;
                button.style.setProperty('--swatch-accent', theme.accent);
                button.innerHTML = `
                    <span class="theme-swatch-dot" style="background:${theme.bg}"></span>
                    <span class="theme-swatch-label">
                        <strong>${theme.label}</strong>
                        <span>${theme.hint}</span>
                    </span>
                `;

                button.addEventListener('click', async () => {
                    await this.applyTheme(key);
                    this.closePopover();
                });

                this.popover.appendChild(button);
            });
        }

        async applyTheme(key, { persist = true, rerender = true } = {}) {
            const theme = this.themes[key];
            if (!theme) return;

            this.currentTheme = key;
            document.documentElement.dataset.theme = key;

            if (persist) {
                localStorage.setItem(this.storageKey, key);
            }

            this.popover.querySelectorAll('.theme-swatch').forEach((button) => {
                button.classList.toggle('active', button.dataset.theme === key);
            });

            if (rerender && typeof this.onThemeChange === 'function') {
                await this.onThemeChange(theme);
            }
        }

        closePopover() {
            if (this.switcher) this.switcher.classList.remove('open');
        }
    }

    runtime.ThemeManager = ThemeManager;
})(window.HtmlSlidesRuntime = window.HtmlSlidesRuntime || {});
