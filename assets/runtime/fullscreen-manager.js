(function (runtime) {
    runtime.FullscreenManager = class FullscreenManager {
        init() {
            this.fsBtn = document.getElementById('fsToggle');
            if (!this.fsBtn) return;

            this.render(false);
            this.fsBtn.addEventListener('click', () => this.toggle());
            document.addEventListener('fullscreenchange', () => this.render(!!document.fullscreenElement));
            document.addEventListener('keydown', (event) => {
                const active = runtime.getActiveElementSafe();
                if ((event.key === 'f' || event.key === 'F') && !active.isContentEditable && active.tagName !== 'INPUT') {
                    event.preventDefault();
                    this.toggle();
                }
            });
        }

        render(active) {
            if (!this.fsBtn) return;
            if (active) {
                this.fsBtn.innerHTML = '<i data-lucide="minimize"></i>[ 退出全屏 ]';
                this.fsBtn.classList.add('fs-active');
            } else {
                this.fsBtn.innerHTML = '<i data-lucide="maximize"></i>[ 全屏 ]';
                this.fsBtn.classList.remove('fs-active');
            }
            runtime.refreshLucideIcons();
        }

        toggle() {
            if (!document.fullscreenElement) {
                document.documentElement.requestFullscreen().catch(() => {});
            } else {
                document.exitFullscreen();
            }
        }
    };
})(window.HtmlSlidesRuntime = window.HtmlSlidesRuntime || {});
