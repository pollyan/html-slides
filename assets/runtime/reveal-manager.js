(function (runtime) {
    runtime.RevealManager = class RevealManager {
        init() {
            const revealObserver = new IntersectionObserver((entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) entry.target.classList.add('active');
                    else entry.target.classList.remove('active');
                });
            }, { threshold: 0.1 });

            document.querySelectorAll('.reveal').forEach((el) => revealObserver.observe(el));
        }
    };
})(window.HtmlSlidesRuntime = window.HtmlSlidesRuntime || {});
