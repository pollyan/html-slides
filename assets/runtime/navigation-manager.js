(function (runtime) {
    runtime.NavigationManager = class NavigationManager {
        constructor(slides) {
            this.slides = Array.from(slides);
        }

        init() {
            this.renderNavDots();
            this.bindKeyboardNavigation();
        }

        currentSlideIndex() {
            return this.slides.findIndex((slide) => {
                const rect = slide.getBoundingClientRect();
                return rect.top >= -10 && rect.top <= window.innerHeight / 2;
            });
        }

        scrollTo(index) {
            if (index < 0 || index >= this.slides.length) return;
            this.slides[index].scrollIntoView({ behavior: 'smooth' });
        }

        renderNavDots() {
            const navContainer = document.getElementById('navDots');
            if (!navContainer) return;

            navContainer.innerHTML = '';
            this.slides.forEach((slide, index) => {
                const dot = document.createElement('div');
                dot.className = index === 0 ? 'nav-dot active' : 'nav-dot';
                dot.title = `第 ${index + 1} 页`;
                dot.addEventListener('click', () => slide.scrollIntoView({ behavior: 'smooth' }));
                navContainer.appendChild(dot);
            });

            const dots = Array.from(document.querySelectorAll('.nav-dot'));
            const scrollObserver = new IntersectionObserver((entries) => {
                entries.forEach((entry) => {
                    if (!entry.isIntersecting) return;
                    const index = this.slides.indexOf(entry.target);
                    dots.forEach((d) => d.classList.remove('active'));
                    if (dots[index]) dots[index].classList.add('active');
                });
            }, { threshold: 0.5 });

            this.slides.forEach((slide) => scrollObserver.observe(slide));
        }

        bindKeyboardNavigation() {
            document.addEventListener('keydown', (event) => {
                const active = runtime.getActiveElementSafe();
                if (active.isContentEditable) return;

                const currentSlide = this.currentSlideIndex();
                if (event.key === 'ArrowDown' || event.key === 'ArrowRight' || (event.key === ' ' && !window.editor?.isActive)) {
                    event.preventDefault();
                    this.scrollTo(Math.min(currentSlide + 1, this.slides.length - 1));
                } else if (event.key === 'ArrowUp' || event.key === 'ArrowLeft') {
                    event.preventDefault();
                    this.scrollTo(Math.max(currentSlide - 1, 0));
                }
            });
        }
    };
})(window.HtmlSlidesRuntime = window.HtmlSlidesRuntime || {});
